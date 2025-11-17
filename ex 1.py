import pandas as pd
import csv

df = pd.read_csv("feedbacks.csv", sep=",", encoding='utf-8')

media = df.groupby("curso")["nota"].mean()
print(media)

melhor = media.max()
pior = media.min()
melhor_curso = media.idxmax()
pior_curso = media.idxmin()
print(f"O curso com maior avaliação é {melhor_curso} ({melhor:.2f} estrelas) e o pior é {pior_curso} ({pior:.2f} estrelas).")

recomendacoes = df[df["recomendaria"] == "Sim"]
quantidade_por_curso = recomendacoes.groupby("curso")["recomendaria"].count()
print(quantidade_por_curso)

feedbacks_por_dia = df.groupby("data")["recomendaria"].count()
print(feedbacks_por_dia)

feedbacks_negativos = df[df["nota"] <= 2]
print(feedbacks_negativos)

feedbacks_negativos.to_csv("feedbacks_negativos.csv", index=False, sep=",", encoding="utf-8")

print("Relatório gerado com sucesso!")
