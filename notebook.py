# Install Google Gemini SDK

import google.generativeai as genai
from datetime import datetime

# Insert your Gemini API key here
GEMINI_API_KEY = "your api key"

genai.configure(api_key=GEMINI_API_KEY)

class LumenCareAgent:
    def __init__(self, name="LumenCare", instruction="You are a chronic illness assistant."):
        self.name = name
        self.instruction = instruction
        self.memory = []

    def chat(self, user_input):
        self.memory.append({"user": user_input})

        model = genai.GenerativeModel("gemini-2.5-flash-lite")

        prompt = f"""
You are {self.name}, a chronic illness health concierge.

User history: {self.memory}

Current user message: {user_input}

Respond with empathy and actionable advice.
"""


        response = model.generate_content(prompt).text
        self.memory.append({"agent": response})
        return response
    
def bmi(weight, height):
    return round(weight / (height/100)**2, 2)

def bp_risk(systolic, diastolic):
    if systolic >= 140 or diastolic >= 90:
        return "High blood pressure – immediate lifestyle adjustments recommended."
    elif systolic >= 130 or diastolic >= 80:
        return "Elevated BP – monitor regularly."
    return "Normal BP range."

def diabetes_food_advice(food):
    model = genai.GenerativeModel("gemini-1.5-flash")
    return model.generate_content(
        f"Is {food} safe for type‑2 diabetes? Give a short answer.").text

lumen = LumenCareAgent()

print(lumen.chat("I have high blood pressure. What should I eat today?"))