import gradio as gr
from bot import buscar_respuesta

#Función para ir almacenando el historial
def responder(mensaje, historial):
 respuesta = buscar_respuesta(mensaje)
 historial.append([mensaje, respuesta])
 return "", historial

#Creación de app de Gradio usando Blocks
with gr.Blocks() as demo:
 gr.Markdown("## Chatbot ElectroWord") #Título

 #Mensaje inicial
 chatbot = gr.Chatbot(
    label="Historial de conversación",
    value=[["", "Hola, soy el chatbot de ElectroWord. ¿En qué puedo ayudarle?"]]
 )
 msg = gr.Textbox(placeholder="Escribe tu mensaje aquí...") #Donde el usuario escribe
 clear = gr.Button("Limpiar historial") #Para limpiar 

 #Cuando el usuario pulsa "Enter" se procederá a responder el mensaje en función del 
 #historial almacenado y el texto actual
 msg.submit(responder, [msg, chatbot], [msg, chatbot])
 
 # Vincula el botón de "Limpiar historial" con una función que devuelve el historial vacío
 clear.click(lambda: [], None, chatbot)

#Lanza el servidor local de Gradio y abre la interfaz en el navegador
if __name__ == "__main__":
 demo.launch()

# para ejecutar app escribir en la terminal python app.py 
# y abrir con navegador el enlace
