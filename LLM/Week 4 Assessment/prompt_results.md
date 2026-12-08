# Prompt Evaluation Results

## Version 1

Prompt: prompts/v1.txt

| ID | Actual Category | Predicted Category | Actual Priority | Predicted Priority |
|---|---|---|---|---|
| 1 | Billing | | High | |
| 2 | Account Access | | Medium | |
| 3 | Technical Support | | High | |
| 4 | Shipping | | Medium | |
| 5 | Cancellation/Refund | | Medium | |
| 6 | Billing | | Medium | |
| 7 | Account Access | | High | |
| 8 | Technical Support | | High | |
| 9 | Shipping | | Low | |
| 10 | Cancellation/Refund | | Medium | |
| 11 | Billing | | Low | |
| 12 | Account Access | | High | |
| 13 | Technical Support | | Medium | |
| 14 | Shipping | | High | |
| 15 | Cancellation/Refund | | Medium | |




### Version 1 Accuracy

- Total tickets: 15
- Correct categories: 15
- Category accuracy: 100%
- Correct priorities: 15
- Priority accuracy: 100%

Version 1 correctly classified all 15 tickets in this test.


### Version 2 Accuracy

- Total tickets: 15
- Correct categories: 15
- Category accuracy: 100%
- Correct priorities: 15
- Priority accuracy: 100%

Version 2 correctly classified all 15 tickets in this test.


## Prompt Version Comparison

| Prompt Version | Category Accuracy | Priority Accuracy | Main Improvement |
|---|---:|---:|---|
| Version 1 | 100% | 100% | Basic classification instructions |
| Version 2 | 100% | 100% | Clear label definitions and JSON format |
| Version 3 | 100% | 100% | Few-shot examples and consistent JSON output |

## Best Prompt

Version 3 is the best prompt for this test because it includes examples and clearly specifies the expected JSON output. All three versions achieved 100% accuracy on the 15-ticket golden set, so this test does not show an accuracy improvement. Version 3 may help make the output more consistent and easier to validate.



## Chain-of-Thought Prompting Test

I tested a prompt that asks the model to provide a brief explanation along with its classification.

Ticket: The customer says they were charged twice for the same order.

Predicted category: Billing  
Predicted priority: High

The model correctly classified the ticket and gave a short explanation based on the information provided. Asking for an explanation can make the result easier to review, but it does not guarantee better accuracy. Human review is still important for difficult or high-impact cases.


## Sampling Temperature Test

I submitted the same ticket classification prompt three times in ChatGPT.

Expected category: Shipping  
Expected priority: Medium

The responses were consistent across the repeated tests. ChatGPT's normal interface does not provide a temperature setting, so I could not directly compare different temperature values. Temperature can affect randomness in API-based model generation, but repeated responses in ChatGPT do not prove that a specific temperature was used.



## Information Extraction Without JSON

I asked ChatGPT to extract candidate information from a resume using a normal text prompt.

The model correctly extracted the candidate's name, skills, years of experience, and education. The output was readable, but it was not in a machine-readable JSON format, so additional formatting may be needed before using it in a program.



## Information Extraction With JSON Format

I asked ChatGPT to extract the same resume information and return only valid JSON.

The model correctly extracted all four fields. JSON provides a structured, machine-readable format that is easier to process and validate using Python. However, asking for JSON in a prompt is not the same as enabling API JSON mode.



## Pydantic Validation Test

I used Pydantic to validate the extracted resume data. The valid resume data passed validation successfully. When I changed the candidate's years of experience to 75, Pydantic rejected the data because the allowed range is 0 to 50.

This demonstrates that Pydantic helps enforce data types and validation rules before information is used by an application.

