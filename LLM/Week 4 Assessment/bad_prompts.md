# Rewriting Three Bad Prompts

## 1. Bad Prompt: Classification

**Original prompt:**

Classify this ticket.

**Problems:**
- Does not specify allowed categories.
- Does not define priority levels.
- Does not specify the expected output format.

**Improved prompt:**

You are a customer support ticket classification system. Classify the ticket into one of these categories: Billing, Account Access, Technical Support, Shipping, or Cancellation/Refund. Assign a priority of High, Medium, or Low. Return the category and priority in valid JSON.

## 2. Bad Prompt: Information Extraction

**Original prompt:**

Read this resume and tell me about the person.

**Problems:**
- Does not specify which information to extract.
- Output format is unclear.
- Results may be inconsistent.

**Improved prompt:**

Extract the candidate's name, skills, years of experience, and education from the resume. Return only valid JSON using the keys candidate_name, skills, years_of_experience, and education. Do not invent missing information.

## 3. Bad Prompt: Summarization

**Original prompt:**

Summarize this text.

**Problems:**
- Does not specify the summary length.
- Does not identify the intended audience.
- Does not specify the important points to include.

**Improved prompt:**

Summarize the provided text in exactly three sentences using simple English. Include the main topic, two important points, and the overall conclusion. Do not add information that is not present in the original text.
