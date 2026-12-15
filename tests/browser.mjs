import { chromium } from 'playwright';
import assert from 'node:assert/strict';
const browser=await chromium.launch();
try {
 const page=await browser.newPage({viewport:{width:390,height:844}});
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:8000/');
 await page.getByText('Local database ready.',{exact:true}).waitFor();
 const search=async value=>{await page.locator('#term').fill(value);await page.getByRole('button',{name:'Search',exact:true}).click();};
 await search('Keyboard');assert.match(await page.locator('#products').innerText(),/Keyboard/);
 await page.locator('#mode').selectOption('demo');await search("O'Brien Notebook");assert.match(await page.locator('#products').innerText(),/SQL error/);
 await page.locator('#mode').selectOption('safe');await search("O'Brien Notebook");assert.match(await page.locator('#products').innerText(),/O'Brien Notebook/);
 await page.locator('#user').fill('student');await page.locator('#pass').fill('classroom');await page.getByRole('button',{name:'Sign in'}).click();assert.match(await page.locator('#loginresult').innerText(),/accepted/);
 await page.locator('#pass').fill('incorrect');await page.getByRole('button',{name:'Sign in'}).click();assert.match(await page.locator('#loginresult').innerText(),/rejected/);
 for(const key of ['schema','count','orders']){await page.locator('#investigation-type').selectOption(key);await page.getByRole('button',{name:'Run investigation'}).click();assert.equal(await page.locator('#investigation-results table').count(),1);}
 for(const key of ['disclosure','integrity','availability']){await page.locator('#impact-type').selectOption(key);await page.getByRole('button',{name:'Run scenario'}).click();assert.ok(await page.locator('#impact-results table').count()>=2);assert.equal(await page.locator('#challenge-status-'+key).innerText(),'Completed');}
 await page.locator('#investigation-type').selectOption('count');await page.getByRole('button',{name:'Run investigation'}).click();assert.equal(await page.locator('#investigation-results tbody td').innerText(),'4');
 assert.match(await page.locator('#progress').innerText(),/11 of 11/);
 await page.reload();await page.getByText('Local database ready.',{exact:true}).waitFor();assert.match(await page.locator('#progress').innerText(),/11 of 11/);
 await page.getByRole('button',{name:'Reset database'}).click();assert.match(await page.locator('#progress').innerText(),/11 of 11/);
 await page.getByRole('button',{name:'Clear challenge progress'}).click();assert.match(await page.locator('#progress').innerText(),/0 of 11/);
 assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),true,'mobile horizontal overflow');
 assert.deepEqual(errors,[]);
 console.log('PASS eleven challenges, reset, persistence, mobile width and no uncaught errors');
} finally {await browser.close();}
