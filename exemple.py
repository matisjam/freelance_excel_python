import pandas as pd
import requests
from bs4 import BeautifulSoup

# Créer un fichier Excel
data = {"Nom": ["Alice", "Bob", "Charlie"], "Age": [25, 30, 22], "Ville": ["Paris", "Lyon", "Marseille"]}
df = pd.DataFrame(data)
df.to_excel("exemple.xlsx", index=False)

# Lire et modifier Excel
df_lu = pd.read_excel("exemple.xlsx")
df_lu["Age+5"] = df_lu["Age"] + 5
df_lu.to_excel("exemple_modifie.xlsx", index=False)
df_lu.to_csv("exemple_modifie.csv", index=False)

# Scraping basique
url = "https://news.ycombinator.com/"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")
titres = [a.get_text() for a in soup.select("a.storylink")]
df_scrap = pd.DataFrame({"Titre": titres})
df_scrap.to_excel("scraping_news.xlsx", index=False)
df_scrap.to_csv("scraping_news.csv", index=False)
