from hukum_answerer.models import Answer

data = {
        "summary": "Perubahan jenis kelamin dicatat setelah ada penetapan pengadilan.",
    "sections": [
        {
            "title": "Akta dan data kependudukan",
            "content": "Diatur dalam Pasal 56 UU 23/2006.",
            "strength": "strong",
            "sources": [
                {
                    "title": "UU 23/2006",
                    "url": "https://peraturan.bpk.go.id/Details/40202/uu-no-23-tahun-2006",
                    "is_official": True,
                }
            ],
        }
    ],
    "not_found": ["Biaya permohonan di pengadilan"],
}

answer = Answer.model_validate(data)

print(answer.summary)
print(answer.sections[0].strength)
print(answer.sections[0].sources[0].title)
