import pandas as pd
from src.classifier import classify

test = pd.read_csv("data/test_set.csv", dtype={"hs_code": str})

top1 = 0
top3 = 0
wrong = []

for _, row in test.iterrows():
    predictions = [r["hs_code"] for r in classify(row["product"], top_k=3)]
    if predictions[0] == row["hs_code"]:
        top1 += 1
    else:
        wrong.append((row["product"], row["hs_code"], predictions[0]))
    if row["hs_code"] in predictions:
        top3 += 1

n = len(test)
print(f"Test products: {n}")
print(f"Top-1 accuracy: {top1 / n * 100:.1f}%")
print(f"Top-3 accuracy: {top3 / n * 100:.1f}%")

if wrong:
    print("\nMistakes (product, correct code, predicted code):")
    for item in wrong:
        print(item)