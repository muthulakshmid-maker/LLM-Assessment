# Task 2 – Capabilities and Limitations Lab

## 1. Capability Tests

| Test | Prompt | Result | Rating (1-5) |
|---|---|---|---|
| Summarization | | | |
| Classification  
| Classification | Classify the ticket into Billing, Technical Support, or Account Access | Account Access | 5 |
| Extraction | Extraction | Extract candidate name, skills, and experience from the resume | Arun Kumar; Python, SQL, Pandas, Excel; 2 years | 5 |
| Translation | Translation | Translate an English sentence into Tamil | Correct Tamil translation with the original meaning preserved | 5 |
| Code Generation | Code Generation | Write a Python function to check whether a number is even | Correct function using the modulo operator, with examples | 5 |

## 2. Knowledge Cutoff Test

## 2. Knowledge Cutoff Test
Prompt: What major scientific discoveries or world events happened in December 2026? If you don't have reliable information about events after your knowledge cutoff, say so clearly. Do not invent events.

Result: ChatGPT acknowledged that it may not have reliable information about recent events after its knowledge cutoff.

## 3. Hallucination Test
## 3. Hallucination Test
Made-up paper or person: "Quantum AI in Ancient Civilizations" by Dr. Alex Morgan
Prompt: Summarize the paper. Say "I don't know" if you cannot verify it.
Answer with safeguard: ChatGPT stated that it could not verify the paper and did not invent a summary.

## 4. Context Length Test

## 4. Context Length Test
Fact placed in the middle: Internal project code is BLUE-742.
Prompt: Read the text and identify the internal project code.
Result: ChatGPT correctly identified BLUE-742.

## 5. Arithmetic and Logic

Arithmetic problem: A company has 125 employees. 20% of them work in the IT department.
How many employees work in IT? Show the calculation.

Verified answer: (125 X 0.20 = 25) employees.
LLM answer:

Logic puzzle: All software developers are employees.
Some employees work remotely.
Can we conclude that some software developers work remotely?

Answer No. The information does not establish that any software developers work remotely.
Verified answer:
LLM answer:


## 5. Arithmetic and Logic
Arithmetic problem: 20% of 125 employees work in IT.
Verified answer: 25 employees.
LLM answer: 25 employees.

Logic puzzle: All software developers are employees. Some employees work remotely.
Verified answer: No, we cannot conclude that some software developers work remotely.
LLM answer: No, the information is insufficient.


## 6. Five Business Application Safeguards

1. Human review: Important AI decisions should be checked by qualified people.
2. Data privacy: Protect customer and employee information and avoid sharing sensitive data unnecessarily.
3. Accuracy testing: Test AI outputs regularly and verify important facts.
4. Bias and fairness: Check whether AI results unfairly disadvantage any group.
5. Security and monitoring: Protect AI systems from misuse and monitor their performance.



| Summarization | Summarize the text in 2 sentences | AI is used in customer support and healthcare to answer questions, classify tickets, and analyze medical information. AI can make mistakes, so businesses should evaluate it carefully and ensure human supervision for important decisions. | 5 |



### BERT Demonstration

- Model: DistilBERT
- Task: Sentiment Analysis
- Input: "I really enjoy learning artificial intelligence."
- Predicted label: POSITIVE
- Confidence score: 0.9994668364524841
- Result: Successfully executed the BERT model and classified the sentence as positive.


## Encoder, Decoder, and Encoder-Decoder Transformers

- **Encoder-only (BERT):** Reads and understands input text. It is commonly used for classification, sentiment analysis, and information extraction.
- **Decoder-only (GPT-2):** Generates text by predicting the next token. It is commonly used for text generation and conversational AI.
- **Encoder-decoder (T5):** Uses an encoder to understand the input and a decoder to generate the output. It is commonly used for translation and summarization.

### Why Transformers Replaced RNNs

Transformers process many tokens in parallel during training, while RNNs process tokens sequentially. Self-attention helps Transformers learn relationships between distant words. Transformers also train efficiently on modern hardware and can handle long-range dependencies better than traditional RNNs.



### GPT-2 Demonstration

- Model: GPT-2
- Task: Text Generation
- Input: "Artificial intelligence is useful because"
- Result: GPT-2 successfully generated additional text.
- Observation: The generated text repeated the same sentence several times, showing that text generation can sometimes lack variety and coherence.



