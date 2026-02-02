# -*- coding: utf-8 -*-
from odoo import http
from odoo.http import request
import base64
from io import BytesIO
from PIL import Image
import random

class ImagenAleatoria(http.Controller):

    # --- Ruta en la que se expone el WebController ---
    @http.route('/imagen_aleatoria/<int:ancho>/<int:alto>', auth = 'public', cors = '*', type = 'http')
    
    # --- Método que genera y devuelve la imagen aleatoria ---
    def generarImagenAleatoria(self, ancho, alto, **kw):
        
        # --- Crear imagen con las dimensiones que se especifican en la URL ---
        imagen = Image.new('RGB', (ancho, alto))

        # --- Crear una lista para almacenar todos los píxeles ---
        pixeles = []

        # --- Generar valores RGB aleatorios para cada píxel ---
        for y in range(alto):

            for x in range(ancho):

                r = random.randint(0, 255)
                g = random.randint(0, 255)
                b = random.randint(0, 255)

                # --- Añadir el píxel a la lista ---
                pixeles.append((r, g, b))

        # --- Asignar todos los píxeles aleatorios a la imagen ---
        imagen.putdata(pixeles)

        # --- Crear un flujo en memoria para guardar la imagen ---
        fp = BytesIO()

        # --- Guardar la imagen en formato PNG en el flujo de memoria ---
        imagen.save(fp, format='PNG')

        # --- Codificar el flujo de bytes en base64 para poder usarlo en HTML ---
        img_str = base64.b64encode(fp.getvalue()).decode("utf-8")

        # --- Devolver una vista HTML que muestra la imagen ---
        return '<div><img src = "data:image/png;base64,' + img_str + '"/></div>'
