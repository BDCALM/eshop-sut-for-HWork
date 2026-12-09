#!/usr/bin/env python3
"""Start isolated backend/frontend copies and run FR-08 UI checks with Chrome."""
import os, shutil, socket, subprocess, tempfile, time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
OUTPUT=ROOT/'HW06/reports/fr08-ui'

def port():
    with socket.socket() as s:
        s.bind(('127.0.0.1',0)); return s.getsockname()[1]

def wait(p, child):
    for _ in range(150):
        if child.poll() is not None: raise RuntimeError('Isolated server exited')
        try:
            with socket.create_connection(('127.0.0.1',p),timeout=.1): return
        except OSError: time.sleep(.1)
    raise RuntimeError('Isolated server did not start')

def main():
    mod=Path(os.environ.get('HW06_PLAYWRIGHT_PATH','/tmp/hw06-playwright/node_modules/playwright-core'))
    if not mod.is_dir(): raise RuntimeError('Set HW06_PLAYWRIGHT_PATH to an installed playwright-core package')
    OUTPUT.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='hw06-ui-') as t:
        root=Path(t); back=root/'backend'; web=root/'frontend-web'; back.mkdir()
        for name in ('server.js','database.js'): shutil.copy2(ROOT/'backend'/name,back/name)
        (back/'node_modules').symlink_to(ROOT/'backend/node_modules',target_is_directory=True)
        shutil.copytree(ROOT/'frontend-web',web,ignore=shutil.ignore_patterns('node_modules','dist','.env*'))
        (web/'node_modules').symlink_to(ROOT/'frontend-web/node_modules',target_is_directory=True)
        bp,wp=port(),port()
        while wp==bp: wp=port()
        server=back/'server.js'; content=server.read_text(); assert 'const PORT = 3000;' in content
        server.write_text(content.replace('const PORT = 3000;',f'const PORT = {bp};',1))
        env=os.environ.copy(); env['FRONTEND_ORIGINS']=f'http://127.0.0.1:{wp}'
        with (root/'backend.log').open('w') as bl, (root/'vite.log').open('w') as wl:
            backend=subprocess.Popen(['node','server.js'],cwd=back,env=env,stdout=bl,stderr=subprocess.STDOUT)
            frontend=None
            try:
                wait(bp,backend)
                if not (back/'database.sqlite').exists(): raise RuntimeError('Temporary database missing')
                env['VITE_API_URL']=f'http://127.0.0.1:{bp}/api'
                frontend=subprocess.Popen(['node',str(web/'node_modules/vite/bin/vite.js'),'--host','127.0.0.1','--port',str(wp),'--strictPort'],cwd=web,env=env,stdout=wl,stderr=subprocess.STDOUT)
                wait(wp,frontend)
                env.update(HW06_PLAYWRIGHT_PATH=str(mod),HW06_WEB_URL=f'http://127.0.0.1:{wp}',HW06_API_URL=f'http://127.0.0.1:{bp}/api',HW06_UI_OUTPUT=str(OUTPUT))
                subprocess.run(['node',str(ROOT/'HW06/scripts/test_fr08_ui.cjs')],cwd=root,env=env,check=True,timeout=90)
            finally:
                if frontend: frontend.terminate(); frontend.wait(timeout=5)
                backend.terminate(); backend.wait(timeout=5)

if __name__=='__main__': main()
