#!/usr/bin/env python3
"""
NBA 今日赛事结果抓取
"""

import json
import urllib.request
import urllib.error
from datetime import datetime

def fetch_nba_games():
    """抓取 NBA 今日比赛"""
    try:
        # 使用 Playwright 容器抓取
        req = urllib.request.Request(
            'http://localhost:3001/scrape',
            data=json.dumps({
                'url': 'https://www.nba.com/games',
                'selector': '[data-testid="game-card"], .game-card, [class*="game"]'
            }).encode('utf-8'),
            method='POST',
            headers={'Content-Type': 'application/json'}
        )
        
        with urllib.request.urlopen(req, timeout=120) as response:
            return json.loads(response.read().decode('utf-8'))
    except Exception as e:
        return {'error': str(e)}

def main():
    """主函数"""
    today = datetime.now().strftime('%Y-%m-%d')
    print(f"🏀 NBA 今日赛事 [{today}]")
    print()
    
    data = fetch_nba_games()
    
    if 'error' in data:
        print(f"❌ 抓取失败: {data['error']}")
        return
    
    print(json.dumps(data, ensure_ascii=False, indent=2))

if __name__ == '__main__':
    main()
