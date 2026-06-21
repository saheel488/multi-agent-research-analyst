from agents.gemini_client import model
response = model.generate_content("Explain Agentic AI in 3 lines.")
print(response.text)