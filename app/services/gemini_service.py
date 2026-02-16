import os
import json
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

def compare_resume_with_job(resume_text: str, job_description: str):
    # We know this works now!
    api_key = os.getenv("GEMINI_API_KEY")
    
    # Initialize the client specifically for Google AI (not Vertex)
    client = genai.Client(api_key=api_key, http_options={'api_version': 'v1beta'})

    try:
        # Force JSON mode so we don't have to clean up ```json strings
        config = types.GenerateContentConfig(
            response_mime_type='application/json',
            temperature=0.1
        )

        prompt = f"""
        Analyze this resume against the job description.
        RESUME: {resume_text}
        JD: {job_description}
        Return a JSON object with: recommendations, summary, key_matches, missing_elements.
        """

        # Using 1.5-flash as it's the most reliable for Free Tier
        response = client.models.generate_content(
            model="gemini-2.5-flash-lite", 
            contents=prompt,
            config=config
        )

        print("--- AI RESPONSE RECEIVED ---")
        return json.loads(response.text)

    except Exception as e:
        # This will catch the 400 error and tell us EXACTLY why
        print(f"--- API ERROR: {e} ---")
        raise e