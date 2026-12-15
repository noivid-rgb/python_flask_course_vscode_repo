import os

from openai import OpenAI

# ⚠️ 提醒：請小心保護您的 API Key，實際使用時盡量不要公開貼出
# https://openrouter.ai/workspaces/default/keys
API_KEY = os.getenv("OPENROUTER_API_KEY")
if not API_KEY:
    raise RuntimeError("請先設定 OPENROUTER_API_KEY 環境變數。")

# 1. 設定 OpenRouter API
client = OpenAI(
    api_key=API_KEY,
    base_url="https://openrouter.ai/api/v1",
    timeout=30.0,
    max_retries=0,
    default_headers={
        "HTTP-Referer": "https://localhost",
        "X-Title": "My_RAG_Test",
    },
)

# 2. 準備「退貨政策」的假文本（這就是 RAG 裡的 Retrieve 檢索到的 Context）
return_policy_context = """
【星際雜貨店 - 2026年最新退貨政策】
1. 一般商品：購買後 7 日內憑原實體發票可全額退款。
2. 數位/電子產品：一經拆封連網即啟動保固，恕不接受退換貨。若為新品不良，需於 3 日內攜帶至門市由工程師判定。
3. 魔法藥水與特價促銷品：基於衛生與安全考量，售出後概不退換。
4. 退貨方式：本公司目前僅接受「實體門市退貨」，不提供郵寄或宅配退貨服務。
"""


# 3. 建立一個函數來處理使用者的問題
def ask_mini_rag(user_question):
    print(f"👤 使用者問：{user_question}")

    # 4. 組合最終的 Prompt
    final_prompt = f"""
    你是一個專業的客服助理。請「僅根據」以下提供的參考資料來回答問題。
    如果資料中沒有答案，請回答「我不知道」或「參考資料中未提供此資訊」，絕對不可以自己編造答案。

    參考資料：
    {return_policy_context}

    使用者問題：{user_question}
    """

    try:
        # 5. 將組合好的 Prompt 送給 OpenRouter 模型
        response = client.chat.completions.create(
            model="openrouter/free",
            messages=[{"role": "user", "content": final_prompt}],
            temperature=0.1,  # 將溫度調低，讓 AI 的回答更穩定、更貼近文本
        )

        # 取得並印出 AI 的回答
        ai_reply = response.choices[0].message.content
        print(f"🤖 AI 回答：\n{ai_reply}\n")
        print("-" * 50)

    except Exception as e:
        print(f"發生錯誤：{e}")


# ======================================
# 步驟三：開始測試！觀察 AI 的表現
# ======================================
if __name__ == "__main__":
    print("--- 測試開始 ---\n")

    # 測試 1：正常範圍內的問題
    ask_mini_rag("我昨天買了一件衣服（一般商品），想退貨可以郵寄給你們嗎？")

    # 測試 2：邊界條件的問題
    ask_mini_rag("我買的電子手錶已經拆封連上網路了，覺得顏色不喜歡可以退嗎？")

    # 測試 3：超出文本範圍的問題
    ask_mini_rag("請問你們店裡有賣皮卡丘的玩偶嗎？")

    # 測試 4：常識陷阱
    ask_mini_rag("我在網路上查到消保法規定有7天鑑賞期，所以我昨天買的魔法藥水應該可以退貨吧？")