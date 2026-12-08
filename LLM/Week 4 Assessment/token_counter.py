import json
import re
import tiktoken

encoding = tiktoken.get_encoding("cl100k_base")

sentence = "Large language models can understand and generate text."

paragraph = """
Artificial intelligence is changing the way people work.
Large language models can summarize documents, answer questions,
classify customer tickets, and extract information from resumes.
However, their answers should be checked for accuracy.
"""

page = paragraph * 12

json_text = json.dumps(
    {
        "name": "Arun Kumar",
        "skills": ["Python", "SQL", "Pandas"],
        "years_experience": 2,
    },
    indent=2,
)

tamil_sentence = "வணக்கம், நீங்கள் எப்படி இருக்கிறீர்கள்?"

texts = {
    "Sentence": sentence,
    "Paragraph": paragraph,
    "Page": page,
    "JSON": json_text,
    "Tamil Sentence": tamil_sentence,
}

print("TEXT TOKEN COUNT RESULTS")
print("-" * 65)
print(f"{'Text Type':<20} {'Words':>10} {'Tokens':>10} {'Words/Token':>15}")
print("-" * 65)

for text_type, text in texts.items():
    token_count = len(encoding.encode(text))

    word_count = len(re.findall(r"\b\w+\b", text))

    words_per_token = word_count / token_count if token_count > 0 else 0

    print(
        f"{text_type:<20} {word_count:>10} {token_count:>10} {words_per_token:>15.3f}"
    )


print("\nCONTEXT WINDOW CHECK")
print("-" * 60)
print(f"{'Text Type':<20} {'Tokens':>10} {'8k Window':>12} {'128k Window':>15}")
print("-" * 60)

for text_type, text in texts.items():
    token_count = len(encoding.encode(text))

    fits_8k = "Yes" if token_count <= 8000 else "No"
    fits_128k = "Yes" if token_count <= 128000 else "No"

    print(f"{text_type:<20} {token_count:>10} {fits_8k:>12} {fits_128k:>15}")
