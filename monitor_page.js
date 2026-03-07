#!/usr/bin/env node
const puppeteer = require('/home/node/.openclaw/puppeteer/node_modules/puppeteer');

async function monitorPage(url) {
    try {
        // 连接到 browserless 容器
        const browser = await puppeteer.connect({
            browserWSEndpoint: 'ws://localhost:3000',
            defaultViewport: { width: 1920, height: 1080 }
        });
        
        const page = await browser.newPage();
        
        // 设置用户代理
        await page.setUserAgent('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36');
        
        console.log(`正在访问: ${url}`);
        await page.goto(url, { waitUntil: 'networkidle2', timeout: 60000 });
        
        // 模拟人类浏览行为
        console.log('模拟人类行为...');
        await page.mouse.move(100, 100, { steps: 10 });
        await page.waitForTimeout(2000);
        await page.mouse.move(500, 400, { steps: 15 });
        await page.waitForTimeout(1500);
        
        // 滚动页面
        await page.evaluate(() => window.scrollBy(0, 500));
        await page.waitForTimeout(1000);
        
        const title = await page.title();
        const url_final = page.url();
        
        console.log('\n✅ 监控完成');
        console.log('标题:', title);
        console.log('最终URL:', url_final);
        
        await browser.close();
        
    } catch (err) {
        console.error('❌ 错误:', err.message);
    }
}

const url = process.argv[2] || 'https://example.com';
monitorPage(url);
