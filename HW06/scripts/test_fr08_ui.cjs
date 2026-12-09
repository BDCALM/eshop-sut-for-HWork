// Run via run_fr08_ui.py against the isolated test servers.
const {chromium} = require(process.env.HW06_PLAYWRIGHT_PATH);
const fs = require('fs');
const path = require('path');
const base = process.env.HW06_WEB_URL;
const output = process.env.HW06_UI_OUTPUT;
const api = process.env.HW06_API_URL;
const results = [];
function record(id, title, pass, detail) { results.push({id,title,status:pass?'PASS':'FAIL',detail}); }
(async () => {
  const browser = await chromium.launch({executablePath: '/usr/bin/google-chrome', headless: true, args:['--no-sandbox']});
  try {
    const ctx = await browser.newContext({viewport:{width:1200,height:850}});
    const page = await ctx.newPage();
    page.on('dialog', dialog => dialog.accept());
    await page.goto(base + '/login');
    await page.locator('form input').nth(0).fill('test@eshop.com');
    await page.locator('form input').nth(1).fill('Test1234!');
    await Promise.all([page.waitForURL(base + '/'), page.getByRole('button',{name:'Sign In'}).click()]);
    const add = page.getByRole('button',{name:'Thêm vào giỏ'});
    await add.first().waitFor();
    const names = await page.locator('div.grid h2').allTextContents();
    await add.nth(0).click(); await add.nth(1).click();
    await page.getByRole('link',{name:'Giỏ hàng'}).click();
    await page.locator('tbody tr').first().waitFor();
    const rows = await page.locator('tbody tr').count();
    await page.getByRole('button',{name:'Tiến hành thanh toán'}).click();
    await page.locator('main li').first().waitFor();
    const listed = await page.locator('main li').allTextContents();
    record('UI-01','Checkout hiển thị hai sản phẩm',rows===2 && names.slice(0,2).every(n=>listed.some(t=>t.includes(n))),`Giỏ ${rows} dòng; checkout ${listed.length} dòng.`);
    const value = await page.locator('input[type=number]').inputValue();
    const values = await page.locator('main li').allTextContents();
    const sum = values.reduce((a,v)=>{const m=v.match(/—\s*([\d.,\s]+)\s*₫/); return a+(m?Number(m[1].replace(/\D/g,'')):NaN);},0);
    record('UI-02','Tổng bằng tổng các sản phẩm hiển thị',Number(value)===sum,`Tổng input ${value}; tổng các dòng ${sum}.`);
    const editable = await page.locator('input[type=number]').isEditable();
    record('UI-03','Tổng thanh toán không chỉnh sửa được',!editable,`Trường tổng ${editable?'có thể':'không thể'} chỉnh sửa.`);
    const addressInputs = await page.locator('main textarea, main input[name*=address i], main input[placeholder*="địa chỉ" i]').count();
    results.push({id:'UI-07',title:'Trường địa chỉ tại checkout',status:'OBSERVATION_ONLY',detail:`Số trường địa chỉ quan sát được: ${addressInputs}; cần đối chiếu yêu cầu UI.`});
    await page.screenshot({path:path.join(output,'checkout-truoc-thanh-toan.png'),fullPage:true});
    await Promise.all([page.waitForResponse(r=>r.url().endsWith('/api/checkout') && r.request().method()==='POST'), page.getByRole('button',{name:'Xác Nhận Thanh Toán'}).click()]);
    const success = await page.getByText('Thanh toán thành công!').isVisible();
    record('UI-04','Hiển thị phản hồi thanh toán thành công',success,`Thông báo thành công hiển thị: ${success}.`);
    const orders=await page.evaluate(async api=>{const t=localStorage.getItem('token'); const r=await fetch(api+'/orders/my-orders',{headers:{Authorization:'Bearer '+t}}); return {status:r.status,body:await r.json()};},api);
    const persisted=Array.isArray(orders.body)&&orders.body.length>0&&orders.body[0].total_amount===sum;
    record('UI-08','Tổng đơn được lưu bằng tổng giỏ',persisted,`GET lịch sử HTTP ${orders.status}; tổng đơn khớp: ${persisted}.`);
    await page.screenshot({path:path.join(output,'checkout-thanh-cong.png'),fullPage:true});
    await page.getByRole('link',{name:'Giỏ hàng'}).click();
    const empty = await page.getByText('Giỏ hàng của bạn đang trống').isVisible().catch(()=>false);
    record('UI-05','Giỏ giao diện được xóa sau thanh toán',empty,`Giao diện giỏ rỗng: ${empty}.`);
    await page.screenshot({path:path.join(output,'gio-sau-thanh-toan.png'),fullPage:true});
    await ctx.close();
    const guest = await browser.newContext(); const p = await guest.newPage();
    let alerts=[]; p.on('dialog',async d=>{alerts.push(d.message()); await d.accept();});
    await p.goto(base); const guestAdd=p.getByRole('button',{name:'Thêm vào giỏ'}); await guestAdd.first().waitFor(); await guestAdd.first().click();
    await p.getByRole('link',{name:'Giỏ hàng'}).click(); await p.getByRole('button',{name:'Tiến hành thanh toán'}).click();
    await p.waitForURL('**/login', {timeout:5000}).catch(()=>{});
    record('UI-06','Giỏ yêu cầu đăng nhập trước khi thanh toán',p.url().endsWith('/login') && alerts.length>0,`Chuyển tới trang đăng nhập: ${p.url().endsWith('/login')}; số hộp thoại: ${alerts.length}.`);
    await guest.close();
    const emptyCtx=await browser.newContext(); const e=await emptyCtx.newPage(); e.on('dialog',d=>d.accept());
    await e.goto(base+'/login'); await e.locator('form input').nth(0).fill('test@eshop.com'); await e.locator('form input').nth(1).fill('Test1234!');
    await Promise.all([e.waitForURL(base+'/'),e.getByRole('button',{name:'Sign In'}).click()]);
    const history=()=>e.evaluate(async api=>{const t=localStorage.getItem('token'); const r=await fetch(api+'/orders/my-orders',{headers:{Authorization:'Bearer '+t}}); const v=await r.json(); return Array.isArray(v)?v.length:null;},api);
    const before=await history(); await e.goto(base+'/checkout'); let checkoutStatus=null;
    const click=await e.getByRole('button',{name:'Xác Nhận Thanh Toán'}).isVisible().catch(()=>false);
    if(click){const [response]=await Promise.all([e.waitForResponse(r=>r.url().endsWith('/api/checkout')&&r.request().method()==='POST'),e.getByRole('button',{name:'Xác Nhận Thanh Toán'}).click()]); checkoutStatus=response.status();}
    const after=await history();
    record('UI-09','Giỏ rỗng không tạo đơn (giả định HW06)',before!==null&&after===before,`Cho phép bấm: ${click}; HTTP: ${checkoutStatus}; số đơn trước/sau: ${before}/${after}.`);
    await emptyCtx.close();
  } catch (err) { results.push({id:'SETUP',title:'Thực thi UI',status:'ERROR',detail:String(err).slice(0,700)}); }
  finally { await browser.close(); fs.writeFileSync(path.join(output,'results.json'),JSON.stringify(results,null,2)+'\n'); console.log(JSON.stringify(results)); }
})();
