from dotenv import load_dotenv 
from peta_hukum.llm import ask 

load_dotenv()
print(ask("Gimana cara ganti nama di KTP?"))
