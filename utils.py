# utils.py

from nlp import procesar_texto

#Función para calcular la similitud de Jaccard entre dos frases
def jaccard(a: str, b: str) -> float:
 """Similitud de Jaccard entre dos frases."""
 A, B = procesar_texto(a), procesar_texto(b)

 #Función if por si se encuentra vacío alguno de los dos
 if not A or not B:
     return 0.0
 
 return len(A & B) / len(A | B)