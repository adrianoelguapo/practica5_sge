# -*- coding: utf-8 -*-
from odoo import models, fields
from odoo.exceptions import ValidationError

class LigaPartidoWizard(models.TransientModel):

    _name = 'liga.partido.wizard'                   # --- Nombre del wizard ---
    _description = 'Wizard para crear partidos'     # --- Descripción del wizard ---
    
    # --- Campos del wizard ---
    equipo_casa = fields.Many2one('liga.equipo',string = 'Equipo Local',required = True)        # --- Equipo local ---
    equipo_fuera = fields.Many2one('liga.equipo',string = 'Equipo Visitante',required = True)   # --- Equipo visitante ---
    goles_casa = fields.Integer(string = 'Goles Local',default = 0,required = True)             # --- Goles equipo local ---
    goles_fuera = fields.Integer(string = 'Goles Visitante',default = 0,required = True)        # --- Goles equipo visitante ---
    jornada = fields.Integer(string = 'Jornada',default = 1,required = True)                    # --- Jornada ---
    
    # --- Método para crear el partido ---
    def add_liga_partido(self):

        # --- Obtener referencia del modelo ---
        ligaPartidoModel = self.env['liga.partido']
        
        # --- Recorrer el wizard ya que se hace referencia a todo el modelo ---
        for wiz in self:

            # --- Validar que sean dos equipos diferentes ---
            if wiz.equipo_casa == wiz.equipo_fuera:
                raise ValidationError("El equipo local y visitante no pueden ser el mismo")
            
            # --- Validar que los goles no sean negativos ---
            if wiz.goles_casa < 0 or wiz.goles_fuera < 0:
                raise ValidationError("Los goles no pueden ser negativos")
            
            # --- Crear el partido ---
            ligaPartidoModel.create({

                'equipo_casa': wiz.equipo_casa.id,
                'equipo_fuera': wiz.equipo_fuera.id,
                'goles_casa': wiz.goles_casa,
                'goles_fuera': wiz.goles_fuera,
                'jornada': wiz.jornada,

            })