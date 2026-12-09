#!/usr/bin/env python3
"""Exercise FR-08 against disposable copies of the backend and SQLite database.

Never targets the project database. Requires Node and backend dependencies.
Each case starts a fresh backend because carts live in process memory.
Run: python3 HW06/scripts/test_fr08_isolated.py
"""
import json
import shutil
import socket
import subprocess
import tempfile
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'HW06/reports/fr08-automated-results.json'
NOMINAL = {'total_amount': 30000000, 'shipping_address': '123 Lê Lợi'}
CASES = []

def case(title, category, mode, **values):
    CASES.append({'id': f'TC-FR08-{len(CASES)+1:03}', 'title': title,
                  'category': category, 'mode': mode, **values})

case('Thanh toán một sản phẩm', 'Nghiệp vụ', 'normal')
case('Thanh toán hai sản phẩm khác nhau', 'Nghiệp vụ', 'two_items')
case('Thanh toán số lượng hai', 'Nghiệp vụ', 'quantity')
case('Tổng client nhỏ hơn giỏ', 'Tổng tiền', 'amount', amount=1)
case('Tổng client lớn hơn giỏ', 'Tổng tiền', 'amount', amount=99999999)
case('Tổng client bằng 0', 'Tổng tiền', 'amount', amount=0)
case('Tổng client âm', 'Tổng tiền', 'amount', amount=-1)
case('Tổng client là số thập phân', 'Tổng tiền', 'amount', amount=1.5)
case('Tổng client là chuỗi', 'Tổng tiền', 'amount', amount='1')
case('Tổng client là null', 'Tổng tiền', 'amount', amount=None)
case('Thiếu total_amount', 'Tổng tiền', 'omit_amount')
case('Tổng client là boolean', 'Tổng tiền', 'amount', amount=True)
case('Tổng client là mảng', 'Tổng tiền', 'amount', amount=[])
case('Tổng client bằng giá trị biên lớn', 'Tổng tiền', 'amount', amount=2147483647)
case('Giỏ trống với tổng bằng 0', 'Giỏ hàng', 'empty', amount=0)
case('Giỏ trống với tổng dương', 'Giỏ hàng', 'empty', amount=1)
case('Xóa giỏ sau thanh toán', 'Giỏ hàng', 'cart_cleared')
case('Thanh toán lần hai sau thành công', 'Giỏ hàng', 'repeat')
case('Giỏ của người dùng khác không thay đổi', 'Giỏ hàng', 'isolation')
case('Không có Authorization', 'Xác thực', 'auth_missing')
case('Bearer rỗng', 'Xác thực', 'auth_empty')
case('Token không hợp lệ', 'Xác thực', 'auth_invalid')
case('Sai lược đồ Authorization', 'Xác thực', 'auth_wrong_scheme')
case('Địa chỉ tiếng Việt', 'Địa chỉ', 'address', address='12 Nguyễn Huệ, Đà Nẵng')
case('Địa chỉ một ký tự', 'Địa chỉ', 'address', address='A')
case('Địa chỉ rỗng', 'Địa chỉ', 'address', address='')
case('Địa chỉ khoảng trắng', 'Địa chỉ', 'address', address='   ')
case('Địa chỉ null', 'Địa chỉ', 'address', address=None)
case('Thiếu shipping_address', 'Địa chỉ', 'omit_address')
case('Địa chỉ dạng số', 'Địa chỉ', 'address', address=42)
case('Địa chỉ dạng mảng', 'Địa chỉ', 'address', address=['x'])
case('Địa chỉ dài 256 ký tự', 'Địa chỉ', 'address', address='A'*256)
case('Body JSON rỗng', 'Hợp đồng', 'empty_body')
case('JSON sai cú pháp', 'Hợp đồng', 'malformed')
case('Content-Type không phải JSON', 'Hợp đồng', 'content_type')
case('Không tiết lộ dữ liệu nhạy cảm', 'Hợp đồng', 'sensitive')
assert len(CASES) == 36


def request(base, method, path, body=None, token=None, content_type='application/json', auth=None, raw=None):
    data = raw if raw is not None else (json.dumps(body, ensure_ascii=False).encode() if body is not None else None)
    headers = {'Content-Type': content_type, 'X-Student-Id': '23120242'}
    if token is not None: headers['Authorization'] = 'Bearer ' + token
    if auth is not None: headers['Authorization'] = auth
    req = urllib.request.Request(base+path, data=data, headers=headers, method=method)
    try:
        with urllib.request.urlopen(req, timeout=5) as response:
            code, content = response.status, response.read()
    except urllib.error.HTTPError as exc:
        code, content = exc.code, exc.read()
    try: value = json.loads(content)
    except (ValueError, UnicodeDecodeError): value = None
    return code, value


def run_case(definition, backend):
    with tempfile.TemporaryDirectory(prefix='fr08-case-') as tmp:
        temp = Path(tmp); copy = temp/'backend'; copy.mkdir()
        for name in ('server.js', 'database.js'): shutil.copy2(backend/name, copy/name)
        (copy/'node_modules').symlink_to(backend/'node_modules', target_is_directory=True)
        with socket.socket() as sock:
            sock.bind(('127.0.0.1', 0)); port = sock.getsockname()[1]
        server = copy/'server.js'; source = server.read_text()
        if 'const PORT = 3000;' not in source: raise RuntimeError('Unexpected server port declaration')
        server.write_text(source.replace('const PORT = 3000;', f'const PORT = {port};', 1))
        with (temp/'server.log').open('w') as log:
            process = subprocess.Popen(['node', 'server.js'], cwd=copy, stdout=log, stderr=subprocess.STDOUT)
            try:
                for _ in range(100):
                    if process.poll() is not None: raise RuntimeError('Isolated server exited')
                    try:
                        with socket.create_connection(('127.0.0.1', port), timeout=.1): break
                    except OSError: time.sleep(.05)
                else: raise RuntimeError('Isolated server did not start')
                if not (copy/'database.sqlite').is_file(): raise RuntimeError('Temporary database missing')
                base = f'http://127.0.0.1:{port}'
                status, login = request(base, 'POST', '/api/login', {'email':'test@eshop.com','password':'Test1234!'})
                if status != 200 or not isinstance(login, dict) or not login.get('token'): raise RuntimeError('Login failed')
                token=login['token']; mode=definition['mode']; body=NOMINAL.copy()
                _, products=request(base,'GET','/api/products')
                if not isinstance(products,list) or len(products)<2: raise RuntimeError('Seed products unavailable')
                items=[dict(id=products[0]['id'], name=products[0]['name'], price=products[0]['price'], quantity=2 if mode=='quantity' else 1)]
                if mode=='two_items': items.append(dict(id=products[1]['id'],name=products[1]['name'],price=products[1]['price'],quantity=1))
                expected=sum(i['price']*i['quantity'] for i in items)
                if mode!='empty':
                    for item in items:
                        code,_=request(base,'POST','/api/cart',item,token)
                        if code != 200: raise RuntimeError('Cart setup failed')
                if mode=='isolation':
                    _, b=request(base,'POST','/api/login',{'email':'admin@eshop.com','password':'Admin123!'})
                    other=b['token']; request(base,'POST','/api/cart',items[0],other); _, other_before=request(base,'GET','/api/cart',token=other)
                _,before=request(base,'GET','/api/orders/my-orders',token=token)
                if mode in ('amount','empty'): body['total_amount']=definition['amount']
                if mode=='omit_amount': body.pop('total_amount')
                if mode=='address': body['shipping_address']=definition['address']
                if mode=='omit_address': body.pop('shipping_address')
                if mode=='empty_body': body={}
                auth=None; sendtoken=token
                if mode=='auth_missing': sendtoken=None
                if mode=='auth_empty': sendtoken=None; auth='Bearer'
                if mode=='auth_invalid': sendtoken=None; auth='Bearer invalid'
                if mode=='auth_wrong_scheme': sendtoken=None; auth='Basic '+token
                raw=b'{"shipping_address":' if mode=='malformed' else None
                code,response=request(base,'POST','/api/checkout',body,sendtoken,'text/plain' if mode=='content_type' else 'application/json',auth,raw)
                _,orders=request(base,'GET','/api/orders/my-orders',token=token)
                _,cart=request(base,'GET','/api/cart',token=token)
                if not isinstance(orders,list) or not isinstance(before,list) or not isinstance(cart,list): raise RuntimeError('Verification response invalid')
                created=len(orders)>len(before); order=orders[0] if created else None
                observations={'http_status':code,'order_created':created,'order_total':order.get('total_amount') if order else None,'expected_cart_total':expected if mode!='empty' else 0,'cart_count_after':len(cart)}
                checks=[]
                if mode in ('normal','two_items','quantity','amount','omit_amount','cart_cleared','repeat','isolation','sensitive'):
                    checks.append(('checkout_success', 200<=code<300))
                    checks.append(('server_total_from_cart', bool(order) and order.get('total_amount')==expected))
                if mode in ('normal','two_items','quantity','cart_cleared') and 200<=code<300: checks.append(('cart_cleared',len(cart)==0))
                if mode=='empty': checks.append(('empty_cart_rejected',code>=400 and not created))
                if mode.startswith('auth_'): checks.append(('unauthenticated_rejected',code in (401,403) and not created))
                if mode=='repeat' and 200<=code<300:
                    second,_=request(base,'POST','/api/checkout',body,token); _,orders2=request(base,'GET','/api/orders/my-orders',token=token)
                    observations['second_http_status']=second; checks.append(('repeat_empty_cart_rejected',second>=400 and len(orders2)==len(orders)))
                if mode=='isolation':
                    _, other_after=request(base,'GET','/api/cart',token=other); checks.append(('other_cart_unchanged',other_after==other_before))
                if mode=='sensitive': checks.append(('no_sensitive_fields',isinstance(response,dict) and not any(k in response for k in ('password','token','resetToken','reset_token'))))
                state='PASS' if checks and all(v for _,v in checks) else 'FAIL' if checks else 'OBSERVATION_ONLY'
                return {'id':definition['id'],'title':definition['title'],'status':state,'checks':dict(checks),'observations':observations}
            finally:
                process.terminate(); process.wait(timeout=5)


def main():
    results=[]
    for item in CASES:
        try: result=run_case(item,ROOT/'backend')
        except (OSError,RuntimeError,subprocess.SubprocessError,ValueError,KeyError) as exc:
            result={'id':item['id'],'title':item['title'],'status':'ERROR','error':str(exc)}
        results.append(result)
        print(result['id'], result['status'], flush=True)
    OUT.parent.mkdir(parents=True,exist_ok=True)
    OUT.write_text(json.dumps(results,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('Saved:',OUT)

if __name__=='__main__': main()
