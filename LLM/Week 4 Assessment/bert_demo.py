from transformers import pipeline

classifier = pipeline(
    "sentiment-analysis",
    model="distilbert/distilbert-base-uncased-finetuned-sst-2-english",
)  # type: ignore[call-overload]
text = "I really enjoy learning artificial intelligence."

result = classifier(text)

print("Input:", text)
print("BERT Result:", result)
