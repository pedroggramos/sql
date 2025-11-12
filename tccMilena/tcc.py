import pandas as pd
import gender_guesser.detector as gender

df = pd.read_excel("C:\\Users\\pege1\\Downloads\\Avaliação de Experiência (EQUIPE) (respostas).xlsx")

# print(df.head())

d = gender.Detector()

df["Gênero"] = df["Nome"].apply(lambda x: d.get_gender(x.split()[0]).capitalize())

df.to_excel("avaliacao_com_genero.xlsx", index=False)
