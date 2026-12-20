import { test } from '@playwright/test';
import { pathToFileURL } from 'url';
import path from 'path';
const pageUrl=(name:string)=>pathToFileURL(path.resolve(__dirname,'..',name)).href;
const DEMO=process.env.DEMO??'demo-v1.html';
test(`id локатор — ${DEMO}`,async({page})=>{await page.goto(pageUrl(DEMO));await page.locator('#loginBtn').click();});
test(`AI healing — ${DEMO}`,async({page})=>{test.skip(DEMO==='demo-v1.html','CSS санал v2-ийн шинэ DOM-д зориулагдсан');await page.goto(pageUrl(DEMO));await page.locator('button.btn-primary').click();});
test(`семантик локатор — ${DEMO}`,async({page})=>{await page.goto(pageUrl(DEMO));await page.getByRole('button',{name:'Нэвтрэх'}).click();});
