import os
from openai import OpenAI
from dotenv import load_dotenv

# Cargar variables de entorno
load_dotenv() # [cite: 36, 50]

# Inicializar cliente con la clave API
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY")) # [cite: 37, 38, 52]

# Solicitud al modelo
prompt = "Escribe un saludo tipo 'Hello World' con un toque creativo de IA." # [cite: 40, 53]
response = client.chat.completions.create( # [cite: 40]
    model="gpt-4o-mini", # [cite: 42]
    messages=[{"role": "user", "content": prompt}], # [cite: 43]
    temperature=0.6 # [cite: 43, 54]
)

# Mostrar respuesta
print("Respuesta del modelo:") # [cite: 45]
print(response.choices[0].message.content) # [cite: 46, 56]