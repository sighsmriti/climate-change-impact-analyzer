import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def generate_report(country, predicted_temp, trend, sector, year):

    prompt = f"""
You are a climate scientist.

Country: {country}
Predicted temperature in {year}: {predicted_temp:.2f} °C
Climate trend: {trend}
Sector affected: {sector}

Write a short climate impact report explaining risks and possible mitigation strategies.
Keep it under 120 words.
"""

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content