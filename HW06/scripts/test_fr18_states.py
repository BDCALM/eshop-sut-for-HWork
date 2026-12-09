#!/usr/bin/env python3
"""Exercise FR-10 status rules on a temporary, local EShop backend copy."""
import json, shutil, socket, sqlite3, subprocess, tempfile, time, urllib.error, urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'HW06/reports/fr18-state-results.json'
STATES=['pending','confirmed','shipping','delivered','canceled']
VALID={('pending','confirmed'),('pending','canceled'),('confirmed','shipping'),('confirmed','canceled'),('shipping','delivered')}
CASES=[]
def add(title,mode,**kw): CASES.append({'id':f'TC-FR18-{len(CASES)+1:03}','title':title,'mode':mode,**kw})
for source in STATES:
    for target in STATES:
        outcome='accept' if (source,target) in VALID else 'unspecified' if source==target else 'reject'
        add(f'{source} → {target}','transition',source=source,target=target,outcome=outcome)
for title,body in [('status không thuộc tập',{'status':'unknown'}),('status rỗng',{'status':''}),('status null',{'status':None}),('status dạng số',{'status':1}),('status dạng mảng',{'status':[]}),('thiếu status',{})]:
    add(title,'invalid_status',body=body)
for name,value in [('ID zero','0'),('ID âm','-1'),('ID không tồn tại','999999'),('ID không phải số','abc')]: add(name,'invalid_id',order_id=value)
add('Thiếu Authorization','auth_missing')
add('Luồng đầy đủ pending → confirmed → shipping → delivered','lifecycle')
add('Kiểm soát quyền admin theo SEC-03','authorization_review')
assert len(CASES)==38

def request(base,method,path,body=None,token=None):
    data=json.dumps(body).encode() if body is not None else None
    headers={'Content-Type':'application/json','X-Student-Id':'23120242'}
    if token: headers['Authorization']='Bearer '+token
    req=urllib.request.Request(base+path,data=data,headers=headers,method=method)
    try:
        with urllib.request.urlopen(req,timeout=5) as res: return res.status,json.loads(res.read())
    except urllib.error.HTTPError as err:
        try: value=json.loads(err.read())
        except ValueError: value=None
        return err.code,value

def main():
    with tempfile.TemporaryDirectory(prefix='hw06-fr18-') as tmp:
        backend=Path(tmp)/'backend';backend.mkdir()
        for name in ('server.js','database.js'):shutil.copy2(ROOT/'backend'/name,backend/name)
        (backend/'node_modules').symlink_to(ROOT/'backend/node_modules',target_is_directory=True)
        with socket.socket() as sock:sock.bind(('127.0.0.1',0));port=sock.getsockname()[1]
        source=backend/'server.js';s=source.read_text();assert 'const PORT = 3000;' in s;source.write_text(s.replace('const PORT = 3000;',f'const PORT = {port};',1))
        with (backend/'server.log').open('w') as log:
            proc=subprocess.Popen(['node','server.js'],cwd=backend,stdout=log,stderr=subprocess.STDOUT)
            try:
                for _ in range(100):
                    if proc.poll() is not None:raise RuntimeError('Isolated backend stopped')
                    try:
                        with socket.create_connection(('127.0.0.1',port),timeout=.1):break
                    except OSError:time.sleep(.05)
                else:raise RuntimeError('Isolated backend unavailable')
                db=backend/'database.sqlite'
                if not db.is_file():raise RuntimeError('Temporary database missing')
                base=f'http://127.0.0.1:{port}'; code,login=request(base,'POST','/api/login',{'email':'admin@eshop.com','password':'Admin123!'})
                if code!=200:raise RuntimeError('Admin fixture login failed')
                token=login['token']; results=[]
                for c in CASES:
                    if c['mode']=='authorization_review':
                        results.append({'id':c['id'],'status':'NOT_RUN','reason':'SEC-03 enforcement requires separate review'});continue
                    initial=c.get('source','pending')
                    with sqlite3.connect(db) as conn:
                        cur=conn.execute('INSERT INTO orders (user_id,total_amount,status,shipping_address) VALUES (?,?,?,?)',(2,100000,initial,'Fixture')); oid=cur.lastrowid
                    if c['mode']=='lifecycle':
                        steps=[]
                        for target in ('confirmed','shipping','delivered'):
                            http,_=request(base,'PUT',f'/api/admin/orders/{oid}/status',{'status':target},token)
                            with sqlite3.connect(db) as conn: actual=conn.execute('SELECT status FROM orders WHERE id=?',(oid,)).fetchone()[0]
                            steps.append({'target':target,'http':http,'persisted':actual==target})
                        ok=all(200<=x['http']<300 and x['persisted'] for x in steps)
                        result={'id':c['id'],'steps':steps,'status':'PASS' if ok else 'FAIL'}
                        results.append(result);print(c['id'],result['status'],flush=True);continue
                    order_id=c.get('order_id',str(oid));body=c.get('body',{'status':c.get('target','confirmed')})
                    http,_=request(base,'PUT',f'/api/admin/orders/{order_id}/status',body,None if c['mode']=='auth_missing' else token)
                    with sqlite3.connect(db) as conn:actual=conn.execute('SELECT status FROM orders WHERE id=?',(oid,)).fetchone()[0]
                    expected=c.get('outcome','reject')
                    if expected=='accept': passed=200<=http<300 and actual==c['target']
                    elif expected=='reject': passed=400<=http<500 and actual==initial
                    else:passed=None
                    result={'id':c['id'],'http':http,'state_before':initial,'state_after':actual,'status':'OBSERVATION_ONLY' if passed is None else 'PASS' if passed else 'FAIL'}
                    results.append(result);print(c['id'],result['status'],flush=True)
                OUT.write_text(json.dumps(results,indent=2)+'\n');print('Saved',OUT)
            finally:proc.terminate();proc.wait(timeout=5)
if __name__=='__main__':main()
