"""import PyPDF2
pdf= open("fichierr.pdf","rb")
lect= PyPDF2.PdfReader(pdf)
page= lect.pages[0,1]
print(page.extract_text())"""
imprt pandas as pd
questions = list(range(101, 201))
reponses=[]
for i in range(1,101):
    rep = input(f"Question {i} : ").upper()
    reponses.append(rep)
df = pd.DataFrame({
    "Question": questions,
    "Réponse": reponses
})
print(df.head())