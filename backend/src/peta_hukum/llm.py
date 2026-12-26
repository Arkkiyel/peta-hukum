from google import genai 

MODEL = "gemini-3.5-flash-lite"

def ask(question:str) -> str:
    client = genai.Client() 
    interaction = client.interactions.create(
        model=MODEL,
        input=question,
        store=False, 
    )
    return interaction.output_text 

