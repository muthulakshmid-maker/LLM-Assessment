from transformers import pipeline

generator = pipeline(
    task="text-generation",
    model="openai-community/gpt2",
)

prompt = "Artificial intelligence is useful because"

result = generator(
    prompt,
    max_new_tokens=50,
    do_sample=False,
)

print(result[0]["generated_text"])
