from flask import Flask, request, jsonify
from openai import OpenAI

app = Flask(__name__)

client = OpenAI(api_key="PASTE_YOUR_OPENAI_API_KEY_HERE")

@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json

    prompt = f"""
You are a professional day trading assistant.

Analyze this TradingView alert:

Symbol: {data.get('symbol')}
Price: {data.get('price')}
Signal: {data.get('signal')}
RSI: {data.get('rsi')}
Volume: {data.get('volume')}

Evaluate this bullish momentum setup.

Return:

Momentum Score (1-100)
Trend Strength
Volume Strength
Entry
Stop Loss
Target 1
Target 2
Target 3
Risk Level

Final Decision:
BUY
WATCH
PASS

Explain your reasoning in 3 short sentences.
"""

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt
    )

    return jsonify({
        "analysis": response.output_text
    })

if __name__ == "__main__":
    app.run(port=5000)