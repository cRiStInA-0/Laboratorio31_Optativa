from respuestas import FAQ
from utils import jaccard

#Encargado de recibir la pregunta y responder
def buscar_respuesta(pregunta: str) -> str:
 #Respuesta inicial
 mejor_score = 0.0
 mejor_respuesta = "Lo siento, no tengo respuesta para eso."

 #Recorre la lista
 for faq, resp in FAQ:
  score = jaccard(pregunta, faq) #Se calcula su similitud
  if score > mejor_score:
    #Si tiene un parecido mayor, se guardan 
    #tanto el puntaje como la respuesta
    mejor_score = score
    mejor_respuesta = resp
    
 return mejor_respuesta
