import google.generativeai as genai

genai.configure(api_key="")

model = genai.GenerativeModel("gemini-3.5-flash")

def ask_gemini(question):
    response = model.generate_content(question)
    return response.text