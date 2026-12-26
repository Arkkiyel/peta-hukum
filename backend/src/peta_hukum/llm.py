from google import genai 
from peta_hukum.models import Answer
MODEL = "gemini-3.5-flash-lite"

INSTRUCTIONS = """
Kamu membantu orang awam memahami hukum Indonesia.
Jawab dalam bahasa Indonesia yang sederhana, singkat, dan netral.
Jawab inti pertanyaan di summary, lalu buat section yang memang dibutuhkan.

Kamu belum punya alat pencarian. Karena itu:
- isi strength selalu "insufficient"
- isi sources selalu dengan daftar kosong
- tulis hal yang perlu diperiksa di not_found
"""


def ask(question:str) -> Answer:
    client = genai.Client() 
    interaction = client.interactions.create(
        model=MODEL,
        system_instruction=INSTRUCTIONS,
        input=question,
        response_format={
            "type": "text",
            "mime_type": "application/json",
            "schema": Answer.model_json_schema(),
        },
        store=False, 
    )
    return Answer.model_validate_json(interaction.output_text)



