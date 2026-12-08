import json

resume_data = """
{
    "candidate_name": "Arun Kumar",
    "skills": ["Python", "SQL", "Pandas", "Excel"],
    "years_of_experience": 2,
    "education": "Bachelor's degree in Computer Science"
}
"""

try:
    data = json.loads(resume_data)

    required_fields = ["candidate_name", "skills", "years_of_experience", "education"]

    for field in required_fields:
        if field not in data:
            raise ValueError(f"Missing field: {field}")

    print("JSON is valid!")
    print("All required fields are present.")
    print(data)

except (json.JSONDecodeError, ValueError) as error:
    print("Validation failed:", error)
