const puppeteer = require('puppeteer-core');

async function monitorPage(url, selector) {
    const browser = await puppeteer.connect({
        browserWSEndpoint: 'ws://localhost:3000'
    });
    
    const page = await browser.newPage();
    await page.goto(url, { waitUntil: 'networkidle2', timeout: 60000 });
    
    // 模拟人类行为
    await page.mouse.move(100, 100);
    await page.waitForTimeout(2000);
    await page.mouse.move(200, 300);
    await page.waitForTimeout(1000);
    
    // 获取内容
    const content = await page.content();
    const title = await page.title();
    
    console.log('标题:', title);
    console.log('内容长度:', content.length);
    
    await browser.close();
    return { title, contentLength: content.length };
}

const url = process.argv[2] || 'https://example.com';
monitorPage(url).catch(console.error);
