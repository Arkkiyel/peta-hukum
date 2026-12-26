from dotenv import load_dotenv 
from peta_hukum.llm import ask 

load_dotenv()

answer = ask("Gimana cara ganti nama di KTP?")
print("Ringkasan: ", answer.summary)

for section in answer.sections:
    print()
    print(section.title, "-", section.strength)
    print(section.content)
    print("Sumber: ", section.sources)

print()
print("BELUM DITEMUI: ", answer.not_found)
