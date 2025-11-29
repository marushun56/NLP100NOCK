from transformers import pipeline

# 日本語の感情分析
classifier = pipeline("sentiment-analysis", model="daigo/bert-base-japanese-sentiment")
result = classifier("今日はとてもいい天気ですね！")
print(result)
