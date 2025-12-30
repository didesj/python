import requests

from bs4 import BeautifulSoup

with open("c:/Users/Julien Dides Tessi/OneDrive - Tessi Services/OneDrive - Tessi SA/Documents 1/Perso/python/7168871-apprenez-les-bases-du-langage-python/P3/P3C2/énoncé/index.html", 'r') as file:
    soup = BeautifulSoup(file, 'html.parser')

titre = soup.title.string







