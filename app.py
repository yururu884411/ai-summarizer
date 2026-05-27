from flask import Flask, render_template, request, jsonify
from openai import OpenAI
import os

app = Flask(__name__)
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/summarize', methods=['POST'])
def summarize():
    text = request.json.get('text')
    length = request.json.get('length', '短め')
    
    prompt = f"""
以下のテキストを{length}に要約してください。
重要なポイントだけを残して、わかりやすくまとめてください。

テキスト：
{text}
"""
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "あなたは優秀な要約アシスタントです。"},
            {"role": "user", "content": prompt}
        ]
    )
    
    summary = response.choices[0].message.content
    return jsonify({"summary": summary})

if __name__ == '__main__':
    app.run(debug=True)