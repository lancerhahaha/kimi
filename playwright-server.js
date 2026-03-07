const { chromium } = require('playwright');
const http = require('http');

const server = http.createServer(async (req, res) => {
  if (req.url === '/scrape' && req.method === 'POST') {
    try {
      const browser = await chromium.launch({ headless: true });
      const page = await browser.newPage();
      
      await page.goto('https://www.pokemoncenter-online.com/search/?prefn1=releaseType&prefv1=1&srule=top-new-product', { 
        waitUntil: 'domcontentloaded', 
        timeout: 30000 
      });
      
      // 等待初始内容加载
      await page.waitForTimeout(3000);
      
      // 滚动加载更多商品
      let previousHeight = 0;
      let currentHeight = await page.evaluate(() => document.body.scrollHeight);
      let scrollAttempts = 0;
      const maxScrollAttempts = 20;
      
      while (previousHeight !== currentHeight && scrollAttempts < maxScrollAttempts) {
        previousHeight = currentHeight;
        
        // 滚动到底部
        await page.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
        
        // 等待新内容加载
        await page.waitForTimeout(2000);
        
        currentHeight = await page.evaluate(() => document.body.scrollHeight);
        scrollAttempts++;
        
        console.log(`Scroll attempt ${scrollAttempts}: height ${previousHeight} -> ${currentHeight}`);
      }
      
      // 再等待一下确保所有内容渲染完成
      await page.waitForTimeout(2000);
      
      const products = await page.evaluate(() => {
        const items = document.querySelectorAll('.product-tile, .product-item, [class*="product"]');
        return Array.from(items).slice(0, 100).map(item => {
          const nameEl = item.querySelector('.product-name, .name, h3, h4, p');
          const priceEl = item.querySelector('.price, [class*="price"]');
          const linkEl = item.querySelector('a');
          return {
            name: nameEl?.innerText?.trim()?.substring(0, 100) || '',
            price: priceEl?.innerText?.trim() || '',
            link: linkEl?.href || ''
          };
        }).filter(p => p.name);
      });
      
      const title = await page.title();
      
      await browser.close();
      
      res.writeHead(200, { 'Content-Type': 'application/json' });
      res.end(JSON.stringify({ title, products, count: products.length, scrollAttempts }));
    } catch (err) {
      res.writeHead(500);
      res.end(JSON.stringify({ error: err.message }));
    }
  } else {
    res.writeHead(404);
    res.end();
  }
});

server.listen(3002, '0.0.0.0');
console.log('Server running on http://0.0.0.0:3002');
