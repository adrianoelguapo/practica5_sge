# -*- coding: utf-8 -*-
import logging
import json
import requests
import re
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters

# --- Configuración ---
TOKEN = "8065980041:AAGvcWa6pou6PZaSYPPtmDDVeACXPhU8_U8"
ODOO_URL = "http://localhost:8069/gestion/apirest/socio"

# --- Configuración del log ---
logging.basicConfig(format = '%(asctime)s - %(name)s - %(levelname)s - %(message)s', level = logging.INFO)

# --- Función para parsear la orden que envía el usuario ---
def parsear_orden(text):

    # --- Diccionario para almacenar los parámetros y sus valores ---
    params = {}

    try:

        # --- Expresión regular para encontrar los parámetros y sus valores ---
        coincidencias = re.findall(r'(\w+)\s*=\s*"([^"]+)"', text)

        # --- Se recorren los parámetros encontrados y se añaden al diccionario ---
        for key, value in coincidencias:
            params[key] = value

    except Exception:
        pass

    return params

# --- Función para manejar los mensajes recibidos ---
async def manejar_mensaje(update: Update, context: ContextTypes.DEFAULT_TYPE):

    # --- Se obtiene el texto del mensaje ---
    texto_usuario = update.message.text
    
    # --- Se separa la orden del resto del mensaje ---
    partes = texto_usuario.split(',', 1)
    
    # --- Se elimina espacios en blanco y se pone la primera en mayúscula ---
    orden_cruda = partes[0].strip().capitalize() 
    
    # --- Se define la lista de órdenes válidas ---
    ordenes_validas = ["Crear", "Modificar", "Consultar", "Borrar"]
    
    # --- Si la orden no está en la lista de órdenes permitidas ---
    if orden_cruda not in ordenes_validas:
        await update.message.reply_text("Orden no soportada")
        return

    # --- Si la orden es válida, se extraen los argumentos ---
    params = parsear_orden(texto_usuario)
    orden = orden_cruda.lower() 
    texto_respuesta = ""

    try:

        # --- Caso de creación de un nuevo socio ---
        if orden == "crear":

            # --- Envía un POST con el diccionario de parámetros convertido a JSON ---
            res = requests.post(ODOO_URL, json = params)
            texto_respuesta = f"Socio creado: {res.json()}" if res.status_code == 200 else f"Error: {res.text}"

        # --- Caso de modificación de un socio existente ---
        elif orden == "modificar":

            # --- Envía un PUT para actualizar los datos según el num_socio ---
            res = requests.put(ODOO_URL, json = params)
            texto_respuesta = f"Socio modificado: {res.json()}" if res.status_code == 200 else "Error al modificar."

        # --- Caso de consulta de un socio existente ---
        elif orden == "consultar":

            # Crea un parámetro 'data' que contiene el JSON del num_socio
            payload = {'data': json.dumps({"num_socio": params.get("num_socio")})}
            res = requests.get(ODOO_URL, params = payload)
            texto_respuesta = f"Datos: {res.json()}" if res.status_code == 200 else "Socio no encontrado."

        # --- Caso de borrado de un socio existente ---
        elif orden == "borrar":

            # --- Similar a consultar, envía la instrucción de borrado por num_socio ---
            payload = {'data': json.dumps({"num_socio": params.get("num_socio")})}
            res = requests.delete(ODOO_URL, params = payload)
            texto_respuesta = f"Socio eliminado: {res.json()}" if res.status_code == 200 else "Error al eliminar."

    except Exception as e:

        # --- Si ocurre algún error, se muestra el mensaje de error ---
        texto_respuesta = f"Error: {str(e)}"

    # --- Envía la respuesta de vuelta al chat de Telegram ---
    await update.message.reply_text(texto_respuesta)

# --- Función principal que inicia el bot ---
if __name__ == "__main__":
    
    # --- Se crea la aplicación del bot con el token ---
    app = ApplicationBuilder().token(TOKEN).build()
    
    # --- Se registra el controlador para procesar todos los mensajes de texto ---
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, manejar_mensaje))
    
    # --- Se inicia el bot para que se quede escuhando mensajes ---
    print("Bot iniciado. Esperando mensajes...")
    app.run_polling()