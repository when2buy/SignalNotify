import requests
from datetime import datetime
from main import notify
import config

def get_btc_klines():
    """获取最近7天的15分钟K线数据 (使用 CoinGecko)"""
    # CoinGecko 提供最近7天的数据，自动返回约5分钟间隔
    url = "https://api.coingecko.com/api/v3/coins/bitcoin/market_chart"
    params = {"vs_currency": "usd", "days": 7}
    response = requests.get(url, params=params)
    data = response.json()

    # 提取价格数据 [timestamp, price]
    prices = data["prices"]

    # 采样为约15分钟间隔 (每3个点取1个)
    sampled = prices[::3]

    return sampled

def format_kline_summary(prices):
    """格式化K线数据摘要"""
    if not prices:
        return "No data available"

    current_price = prices[-1][1]
    week_ago_price = prices[0][1]
    high_price = max(p[1] for p in prices)
    low_price = min(p[1] for p in prices)
    change_pct = ((current_price - week_ago_price) / week_ago_price) * 100

    # 获取最近24小时的数据用于趋势分析
    recent_prices = [p[1] for p in prices[-96:]]  # 约24小时

    summary = f"""
=== BTC 7-Day Summary ===
Current Price: ${current_price:,.2f}
7-Day High: ${high_price:,.2f}
7-Day Low: ${low_price:,.2f}
7-Day Change: {change_pct:+.2f}%
Data Points: {len(prices)} (15-min intervals)

Recent 24h Prices (sample):
- 24h ago: ${recent_prices[0]:,.2f}
- 12h ago: ${recent_prices[len(recent_prices)//2]:,.2f}
- Now: ${recent_prices[-1]:,.2f}
"""
    return summary, {
        "current": current_price,
        "high": high_price,
        "low": low_price,
        "change_pct": change_pct,
        "prices_24h": recent_prices
    }

def analyze_with_gpt(kline_summary, price_data):
    """使用 ChatGPT 分析比特币走势"""
    url = "https://api.openai.com/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {config.OPENAI_API_KEY}",
        "Content-Type": "application/json"
    }

    prompt = f"""你是一位专业的加密货币分析师。请根据以下比特币数据进行技术分析：

{kline_summary}

请提供：
1. 当前市场趋势判断（上涨/下跌/震荡）
2. 关键支撑位和阻力位
3. 短期（24-48小时）走势预测
4. 风险提示

请用简洁的中文回答，控制在300字以内。"""

    data = {
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": 500,
        "temperature": 0.7
    }

    response = requests.post(url, headers=headers, json=data)
    result = response.json()

    if "choices" in result:
        return result["choices"][0]["message"]["content"]
    else:
        return f"API Error: {result}"

def send_btc_analysis():
    """主函数：获取数据、分析、发送邮件"""
    print("Fetching BTC kline data...")
    prices = get_btc_klines()

    print("Formatting summary...")
    summary, price_data = format_kline_summary(prices)

    print("Analyzing with ChatGPT...")
    analysis = analyze_with_gpt(summary, price_data)

    # 构建邮件内容
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    email_content = f"""
📊 BTC Analysis Report
Generated: {now}

{summary}

=== ChatGPT Analysis ===
{analysis}

---
Powered by SignalNotify
"""

    print("Sending email...")
    notify("email", email_content)
    print("Done! Email sent successfully.")
    print("\n" + "="*50)
    print(email_content)

if __name__ == "__main__":
    send_btc_analysis()
