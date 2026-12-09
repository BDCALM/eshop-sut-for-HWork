#!/usr/bin/env python3
"""Run selected FR-18 functional extensions on a temporary backend copy."""
import json, shutil, socket, sqlite3, subprocess, tempfile, time, urllib.error, urllib.request
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
OUT=ROOT/'HW06/reports/fr18-ext-functional.json'

def main():
 with tempfile.TemporaryDirectory(prefix='fr18-ext-') as tmp:
  b=Path(tmp)/'backend';b.mkdir()
  for f in ('server.js','database.js'):shutil.copy2(ROOT/'backend'/f,b/f)
  (b/'node_modules').symlink_to(ROOT/'backend/node_modules',target_is_directory=True)
  with socket.socket() as s:s.bind(('127.0.0.1',0));port=s.getsockname()[1]
  p=b/'server.js';source=p.read_text();assert 'const PORT = 3000;' in source;p.write_text(source.replace('const PORT = 3000;',f'const PORT = {port};',1))
  with (b/'server.log').open('w') as log:
   proc=subprocess.Popen(['node','server.js'],cwd=b,stdout=log,stderr=subprocess.STDOUT)
   try:
    for _ in range(100):
     if proc.poll() is not None:raise RuntimeError('backend exited')
     try:
      with socket.create_connection(('127.0.0.1',port),timeout=.1):break
     except OSError:time.sleep(.05)
    else:raise RuntimeError('backend unavailable')
    db=b/'database.sqlite';assert db.exists();base=f'http://127.0.0.1:{port}'
    def request(method,path,body=None,token=None,ctype='application/json'):
     headers={'Content-Type':ctype,'X-Student-Id':'23120242'}
     if token:headers['Authorization']='Bearer '+token
     data=json.dumps(body).encode() if body is not None else None
     req=urllib.request.Request(base+path,data=data,headers=headers,method=method)
     try:
      with urllib.request.urlopen(req,timeout=5) as res:return res.status
     except urllib.error.HTTPError as err:return err.code
    def login(email,password):
     req=urllib.request.Request(base+'/api/login',data=json.dumps({'email':email,'password':password}).encode(),headers={'Content-Type':'application/json'},method='POST')
     with urllib.request.urlopen(req,timeout=5) as res:return json.load(res)['token']
    admin=login('admin@eshop.com','Admin123!'); user=login('test@eshop.com','Test1234!')
    def seed(state):
     with sqlite3.connect(db) as c:return c.execute('INSERT INTO orders (user_id,total_amount,status,shipping_address) VALUES (?,?,?,?)',(2,100000,state,'Fixture')).lastrowid
    def state(oid):
     with sqlite3.connect(db) as c:return c.execute('SELECT status FROM orders WHERE id=?',(oid,)).fetchone()[0]
    results=[]
    oid=seed('pending');code=request('PUT',f'/api/admin/orders/{oid}/status',{'status':'confirmed'},admin,'text/plain');actual=state(oid)
    results.append({'case':'EXT-01','http':code,'state_after':actual,'status':'PASS' if code in (400,415) and actual=='pending' else 'FAIL','note':'400/415 là kỳ vọng giả định'})
    for value in ('CONFIRMED',' confirmed '):
     oid=seed('pending');code=request('PUT',f'/api/admin/orders/{oid}/status',{'status':value},admin);actual=state(oid)
     results.append({'case':'EXT-03','value':value,'http':code,'state_after':actual,'status':'PASS' if 400<=code<500 and actual=='pending' else 'FAIL','note':'Giả định enum chữ thường nghiêm ngặt'})
    one=seed('confirmed');two=seed('confirmed');code=request('PUT',f'/api/admin/orders/{one}/status',{'status':'shipping'},admin);before_cancel=state(one);other=state(two)
    cancel=request('PUT',f'/api/orders/{one}/cancel',{},user);after_cancel=state(one)
    results.append({'case':'EXT-05','admin_http':code,'first_after_admin':before_cancel,'second_after_admin':other,'user_cancel_http':cancel,'first_after_cancel':after_cancel,'status':'PASS' if 200<=code<300 and before_cancel=='shipping' and other=='confirmed' and 400<=cancel<500 and after_cancel=='shipping' else 'FAIL'})
    OUT.write_text(json.dumps(results,indent=2,ensure_ascii=False)+'\n');print(json.dumps(results,ensure_ascii=False))
   finally:proc.terminate();proc.wait(timeout=5)
if __name__=='__main__':main()
