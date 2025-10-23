# nlp.py
import spacy
import unicodedata

#Normalización del texto
nlp = spacy.load("es_core_news_sm")
def normalizar(texto: str) -> str:
    texto = texto.lower() #Transformar a minuscula
    texto = "".join(
        c for c in unicodedata.normalize("NFD", texto) #descompone el caracter de su marca combinante
        if unicodedata.category(c) !="Mn" #elimina las marcas combinantes (tildes, acentos, etc)
        )
    return texto

#Procesado con spaCy y salida como conjunto
def procesar_texto(texto: str) -> set:
    texto = normalizar(texto)
    doc = nlp(texto) #spaCy tokeniza y lematiza
    #mantiene sólo palabras, elimina stopword y usa lema
    tokens = [token.lemma_ for token in doc if token.is_alpha and not token.is_stop]
    return set(tokens) #devuelve conjunto de lemas