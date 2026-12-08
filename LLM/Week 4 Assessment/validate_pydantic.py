from pydantic import BaseModel, Field


class Resume(BaseModel):
    candidate_name: str
    skills: list[str]
    years_of_experience: int = Field(ge=0, le=50)
    education: str


resume_data = {
    "candidate_name": "Arun Kumar",
    "skills": ["Python", "SQL", "Pandas", "Excel"],
    "years_of_experience": 75,
    "education": "Bachelor's degree in Computer Science",
}

try:
    resume = Resume(**resume_data)

    print("Pydantic validation successful!")
    print(resume.model_dump())

except Exception as error:
    print("Validation failed:")
    print(error)
