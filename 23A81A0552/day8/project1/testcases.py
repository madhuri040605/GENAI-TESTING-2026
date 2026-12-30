
import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

api=os.getenv("GEMINI_API_KEY")

client=genai.Client(api_key=api)

response=client.models.generate_content(model="openai/gpt-oss-20b",contents="""Generate 5 login page test cases in JSON format
Maintain these JSON keys for every test case:

{
    "id": "TC_001",
    "scenario": "Login Page",
    "title": "Verify valid credentials",
    "precondition": "",
    "test_data": "",
    "steps": "",
    "expected_result": "",
    "actual_result": "Not Run"
""")
print(response.text)