#!/usr/bin/env python3
"""Check ordinary checkout order fields on an isolated temporary backend."""
import json
import shutil
import socket
import subprocess
import tempfile
import time
import urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'HW06/reports/fr08-ext-order.json'

def request(base, method, endpoint, body=None, token=None):
    headers={'Content-Type':'application/json','X-Student-Id':'23120242'}
    if token: headers['Authorization']='Bearer '+token
    data=json.dumps(body).encode() if body is not None else None
    req=urllib.request.Request(base+endpoint,data=data,headers=headers,method=method)
    with urllib.request.urlopen(req,timeout=5) as res: return res.status,json.loads(res.read())

def main():
    with tempfile.TemporaryDirectory(prefix='fr08-order-') as tmp:
        backend=Path(tmp)/'backend'; backend.mkdir()
        for name in ('server.js','database.js'): shutil.copy2(ROOT/'backend'/name,backend/name)
        (backend/'node_modules').symlink_to(ROOT/'backend/node_modules',target_is_directory=True)
        with socket.socket() as sock: sock.bind(('127.0.0.1',0)); port=sock.getsockname()[1]
        source=backend/'server.js'; s=source.read_text(); assert 'const PORT = 3000;' in s
        source.write_text(s.replace('const PORT = 3000;',f'const PORT = {port};',1))
        with (backend/'server.log').open('w') as log:
            proc=subprocess.Popen(['node','server.js'],cwd=backend,stdout=log,stderr=subprocess.STDOUT)
            try:
                for _ in range(100):
                    if proc.poll() is not None: raise RuntimeError('Backend exited')
                    try:
                        with socket.create_connection(('127.0.0.1',port),timeout=.1): break
                    except OSError: time.sleep(.05)
                else: raise RuntimeError('Backend did not start')
                if not (backend/'database.sqlite').exists(): raise RuntimeError('Temporary database missing')
                base=f'http://127.0.0.1:{port}'
                _,login=request(base,'POST','/api/login',{'email':'test@eshop.com','password':'Test1234!'})
                token=login['token']; user=login['user']['id']; _,products=request(base,'GET','/api/products')
                product=products[0]; item={'id':product['id'],'name':product['name'],'price':product['price'],'quantity':1}
                request(base,'POST','/api/cart',item,token)
                status,response=request(base,'POST','/api/checkout',{'total_amount':product['price'],'shipping_address':'123 Le Loi'},token)
                get_status,order=request(base,'GET',f"/api/orders/{response['orderId']}",token=token)
                checks={'checkout_2xx':200<=status<300,'order_readable':get_status==200,'pending':order.get('status')=='pending','owner_matches':order.get('user_id')==user,'address_matches':order.get('shipping_address')=='123 Le Loi'}
                result={'case':'TC-FR08-EXT-03','checkout_status':status,'order_get_status':get_status,'checks':checks,'result':'PASS' if all(checks.values()) else 'FAIL'}
                OUT.write_text(json.dumps(result,indent=2)+'\n'); print(json.dumps(result))
            finally: proc.terminate(); proc.wait(timeout=5)
if __name__=='__main__': main()
