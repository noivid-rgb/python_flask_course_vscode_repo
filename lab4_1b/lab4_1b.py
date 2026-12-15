import math
import os

from openai import OpenAI

# 1. 設定 OpenRouter API
api_key = os.getenv("OPENROUTER_API_KEY")
if not api_key:
    raise RuntimeError("請先設定 OPENROUTER_API_KEY 環境變數。")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
    timeout=30.0,
    max_retries=0,
)


def get_embedding(text: str) -> list[float]:
    response = client.embeddings.create(
        input=text,
        model="openai/text-embedding-3-small",
    )
    return response.data[0].embedding


def cosine_similarity(v1: list[float], v2: list[float]) -> float:
    dot_product = sum(x * y for x, y in zip(v1, v2))
    magnitude_v1 = math.sqrt(sum(x * x for x in v1))
    magnitude_v2 = math.sqrt(sum(y * y for y in v2))
    return dot_product / (magnitude_v1 * magnitude_v2)


if __name__ == "__main__":
    # 2. 定義三個句子並取得向量
    sentence_a = "我喜歡吃香蕉"
    sentence_b = "蘋果是健康的水果"
    sentence_c = "今天天氣真好"

    print("正在將文字轉換為向量，請稍候...")
    vec_a = get_embedding(sentence_a)
    vec_b = get_embedding(sentence_b)
    vec_c = get_embedding(sentence_c)
    print(f"轉換完成！每個句子都被轉換成了 {len(vec_a)} 維的向量。")

    # 3. 計算餘弦相似度並驗證
    sim_ab = cosine_similarity(vec_a, vec_b)
    sim_ac = cosine_similarity(vec_a, vec_c)

    print(f"句子 A: 「{sentence_a}」")
    print(f"句子 B: 「{sentence_b}」")
    print(f"句子 C: 「{sentence_c}」")
    print("-" * 30)
    print(f"A 與 B 的相似度 (都是水果相關): {sim_ab:.4f}")
    print(f"A 與 C 的相似度 (完全無關): {sim_ac:.4f}")
    print("-" * 30)

    if sim_ab > sim_ac:
        print("✅ 實驗成功！證明 A 與 B 的相似度遠大於 A 與 C。")
        print("這代表 AI 確實把「香蕉」和「蘋果」放在了高維度空間中相近的位置！")
    else:
        print("❌ 實驗結果與預期不符。")
