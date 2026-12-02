import pandas as pd
from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")
df = pd.read_csv("data/tariff.csv", dtype={"hs_code": str})
embeddings = model.encode(df["description"].tolist(), convert_to_tensor=True)

def classify(product_text, top_k=3):
    query = model.encode(product_text, convert_to_tensor=True)
    scores = util.cos_sim(query, embeddings)[0]
    top = scores.topk(top_k)
    results = []
    for score, idx in zip(top.values, top.indices):
        row = df.iloc[int(idx)]
        results.append({
            "hs_code": str(row["hs_code"]),
            "description": row["description"],
            "duty_rate": float(row["duty_rate"]),
            "confidence": round(float(score), 3),
        })
    return results

if __name__ == "__main__":
    print(classify("men's cotton t-shirt"))