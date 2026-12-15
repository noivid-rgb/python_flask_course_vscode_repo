import json
import os
from flask import Flask, Response, render_template_string
from openai import OpenAI

app = Flask(__name__)

# 1. 設定 OpenRouter 客戶端
api_key = os.getenv("OPENROUTER_API_KEY")
if not api_key:
    raise RuntimeError("請先設定 OPENROUTER_API_KEY 環境變數。")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

# 2. 前端 HTML 頁面（使用 EventSource 接收 SSE 串流）
HTML_PAGE = """<!DOCTYPE html>
<html lang="zh-TW">
<head>
    <meta charset="UTF-8">
    <title>Lab 4.2 打字機效果</title>
    <style>
        body { font-family: sans-serif; padding: 20px; max-width: 600px; margin: auto; }
        #chat-box {
            border: 1px solid #ccc;
            padding: 15px;
            min-height: 150px;
            border-radius: 8px;
            background-color: #f9f9f9;
            white-space: pre-wrap;
            line-height: 1.5;
        }
        button { padding: 10px 15px; font-size: 16px; cursor: pointer; margin-bottom: 15px; }
    </style>
</head>
<body>
    <h2>🤖 專屬 ChatGPT 打字機介面</h2>
    <button onclick="startChat()">開始生成短詩</button>
    <div id="chat-box"></div>
    <script>
        function startChat() {
            const chatBox = document.getElementById('chat-box');
            chatBox.innerHTML = '';

            const source = new EventSource('/api/chat');

            source.onmessage = function(event) {
                const textChunk = JSON.parse(event.data);
                chatBox.innerHTML += textChunk;
            };

            source.onerror = function() {
                console.log("生成完畢或連線中斷");
                source.close();
            };
        }
    </script>
</body>
</html>"""


@app.route("/")
def index():
    return render_template_string(HTML_PAGE)


@app.route("/api/chat")
def chat_stream():
    def generate():
        stream = client.chat.completions.create(
            model="openrouter/free",
            messages=[{"role": "user", "content": "請寫一首關於寫程式的短詩，大約四句。"}],
            stream=True,
        )

        for chunk in stream:
            if chunk.choices and chunk.choices[0].delta.content is not None:
                content = chunk.choices[0].delta.content
                yield f"data: {json.dumps(content)}\n\n"

    return Response(generate(), mimetype="text/event-stream")


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)