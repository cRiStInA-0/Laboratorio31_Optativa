from bot import buscar_respuesta

def main():
 historial = [] #Para guardar las conversaciones
 print("Chatbot ElectroWord (escribe 'salir' para terminar)\n")

 #Bucle para mantener la conversación
 while True:
    user = input("Tú: ")

    #Función if para salir del sistema
    if user.strip().lower() == "salir":
        print("Bot: ¡Hasta pronto!")
        break

    respuesta = buscar_respuesta(user) #Obtiene la mejor respuesta
    print("Bot:", respuesta) #Responde al usuario
    #Guarda la conversación en el historial
    historial.append((user, respuesta))
    

 print("\n Historial de conversación:")
 for u, b in historial:
     print("Tú:", u)
     print("Bot:", b)


if __name__ == "__main__":
 main()