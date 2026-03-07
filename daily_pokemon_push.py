#!/usr/bin/env python3
"""
宝可梦商品每日推送脚本
每天 11:00 抓取最新商品并发送通知
"""

import json
import urllib.request
import urllib.error
from datetime import datetime

def fetch_products():
    """抓取宝可梦商品"""
    try:
        req = urllib.request.Request(
            'http://localhost:3001/scrape',
            data=b'',
            method='POST',
            headers={'Content-Type': 'application/json'}
        )
        with urllib.request.urlopen(req, timeout=120) as response:
            return json.loads(response.read().decode('utf-8'))
    except Exception as e:
        return {'error': str(e)}

def translate_product_name(name):
    """简单翻译商品名称"""
    translations = {
        'ポケモンプラモコレクション': '宝可梦拼装模型',
        'クイック!! Lite': '快速!! Lite',
        'イーブイ': '伊布',
        'ゼニガメ': '杰尼龟',
        'ピカチュウ': '皮卡丘',
        'ヒトカゲ': '小火龙',
        'フシギダネ': '妙蛙种子',
        'ぽこ あ ポケモン': 'Poké a Pokemon',
        'ぬいぐるみ': '毛绒玩偶',
        'マスコット': '吉祥物挂件',
        'アクリルスタンド': '亚克力立牌',
        'ステッカー': '贴纸',
        'クリアファイル': '透明文件夹',
        'ノート': '笔记本',
        'クッション': '靠垫',
        'ハンドタオル': '手帕',
        'ブロックメモ': '便签本',
        'マスキングテープ': '和纸胶带',
        'スナック': '零食',
        'メタモン': '百变怪',
        'カビゴン': '卡比兽',
        'モジャンボ': '巨蔓藤',
        'てるてるポワルン': '漂浮泡泡',
        '品切れ': '【售罄】',
    }
    
    result = name
    for jp, cn in translations.items():
        result = result.replace(jp, cn)
    return result

def format_products(data):
    """格式化商品列表"""
    if 'error' in data:
        return f"❌ 抓取失败: {data['error']}"
    
    products = data.get('products', [])
    title = data.get('title', '宝可梦中心')
    
    today = datetime.now().strftime('%Y-%m-%d')
    lines = [
        f"🎮 宝可梦每日商品更新 [{today}]",
        f"",
        f"📍 来源: {title}",
        f"📦 共 {len(products)} 个商品",
        f"",
        f"---",
        f""
    ]
    
    # 分类展示
    plamo_items = []
    poke_items = []
    game_items = []
    other_items = []
    
    for p in products:
        name = translate_product_name(p.get('name', ''))
        price = p.get('price', '').replace('\n', ' ')
        link = p.get('link', '')
        
        item_text = f"• {name}\n  💴 {price}"
        
        if '拼装模型' in name:
            plamo_items.append(item_text)
        elif 'Poké a Pokemon' in name:
            poke_items.append(item_text)
        elif 'GAME MUSIC' in name or '火红' in name or '叶绿' in name:
            game_items.append(item_text)
        else:
            other_items.append(item_text)
    
    # 输出分类
    if plamo_items:
        lines.append("🔧 拼装模型系列")
        lines.extend(plamo_items)
        lines.append("")
    
    if poke_items:
        lines.append("🎨 Poké a Pokemon 系列")
        lines.extend(poke_items)
        lines.append("")
    
    if game_items:
        lines.append("🎮 游戏/音乐相关")
        lines.extend(game_items)
        lines.append("")
    
    if other_items:
        lines.append("📎 其他周边")
        lines.extend(other_items[:15])  # 限制数量避免消息太长
        if len(other_items) > 15:
            lines.append(f"... 还有 {len(other_items) - 15} 个商品")
        lines.append("")
    
    lines.append("---")
    lines.append("💡 有感兴趣的商品可以告诉我帮你查看详情")
    
    return '\n'.join(lines)

def main():
    """主函数"""
    data = fetch_products()
    message = format_products(data)
    print(message)
    return message

if __name__ == '__main__':
    main()
