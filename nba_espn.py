#!/usr/bin/env python3
"""
NBA 今日赛事 - 使用 ESPN API
无需浏览器，直接调用 API
"""

import json
import urllib.request
from datetime import datetime, timezone, timedelta

def fetch_nba_games():
    """从 ESPN API 获取今日 NBA 比赛"""
    try:
        # ESPN NBA Scoreboard API
        url = "https://site.api.espn.com/apis/site/v2/sports/basketball/nba/scoreboard"
        
        req = urllib.request.Request(
            url,
            headers={
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.0'
            }
        )
        
        with urllib.request.urlopen(req, timeout=30) as response:
            data = json.loads(response.read().decode('utf-8'))
            return data
    except Exception as e:
        return {'error': str(e)}

def format_game(game):
    """格式化单场比赛信息"""
    home = game['competitions'][0]['competitors'][0]
    away = game['competitions'][0]['competitors'][1]
    
    home_team = home['team']['displayName']
    away_team = away['team']['displayName']
    home_score = home.get('score', '-')
    away_score = away.get('score', '-')
    
    status = game['status']['type']['description']
    
    # 比赛时间 - 转换为日本时间 (UTC+9)
    game_date_str = game.get('date', '')
    game_time_jst = ''
    if game_date_str:
        try:
            # ESPN 时间通常是 UTC
            game_dt = datetime.fromisoformat(game_date_str.replace('Z', '+00:00'))
            jst = timezone(timedelta(hours=9))
            game_dt_jst = game_dt.astimezone(jst)
            game_time_jst = game_dt_jst.strftime('%m/%d %H:%M')
        except:
            game_time_jst = game_date_str
    
    return {
        'home': home_team,
        'away': away_team,
        'home_score': home_score,
        'away_score': away_score,
        'status': status,
        'time': game_time_jst
    }

def main():
    """主函数"""
    jst = timezone(timedelta(hours=9))
    today_jst = datetime.now(jst).strftime('%Y-%m-%d')
    print(f"🏀 NBA 今日赛事 [{today_jst}] (日本时间)\n")
    
    data = fetch_nba_games()
    
    if 'error' in data:
        print(f"❌ 获取失败: {data['error']}")
        return
    
    events = data.get('events', [])
    
    if not events:
        print("今日没有比赛")
        return
    
    print(f"共 {len(events)} 场比赛\n")
    print("=" * 50)
    
    for game in events:
        info = format_game(game)
        print(f"\n🕐 {info['time']} (JST)")
        print(f"{info['away']} vs {info['home']}")
        print(f"比分: {info['away_score']} - {info['home_score']}")
        print(f"状态: {info['status']}")
        print("-" * 50)

if __name__ == '__main__':
    main()
