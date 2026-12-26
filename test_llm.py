from dotenv import load_dotenv
from google import genai

load_dotenv()                 # lit la clé dans .env
client = genai.Client()       # utilise GEMINI_API_KEY

reponse = client.models.generate_content(
    model="gemini-3.8-flash",
    contents="Explique le machine learning en 2 phrases simples.",
)
print(reponse.text)
