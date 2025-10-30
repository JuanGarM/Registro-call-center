import customtkinter as ctk
from tkinter import font
from configuracion import color_bsuperior, color_cuerpo_prin, color_menu_cursor_encima, color_menu_lat
import utilidad.util_ventana as util_ventana
import utilidad.util_imagenes as util_imagenes

class FormularioMestroDesign(ctk.CTk):

    def __init__(self):
        super().__init__()
        self.config_ventana()
        self.paneles()
        self.control_bsuperior()
        

    def config_ventana(self):
        self.title('Registro de Llamadas')
        self.iconbitmap('./images/tlf_dark.ico')
        w, h = 1024, 600
        self.geometry('%dx%d+0+0' % (w, h))
        util_ventana.centrar_root(self, w, h)

    def paneles(self):
        # Barra superior
        self.bsuperior = ctk.CTkFrame(self, fg_color=color_bsuperior, height=50)
        self.bsuperior.pack(side='top', fill='both')

        # Barra lateral
        self.menu_lat = ctk.CTkFrame(self, fg_color=color_menu_lat, width=150)
        self.menu_lat.pack(side='left', fill='both', expand=False)

        # Cuerpo principal
        self.cuerpo_prin = ctk.CTkFrame(self, fg_color=color_cuerpo_prin)
        self.cuerpo_prin.pack(side='right', fill='both', expand=True)

    def control_bsuperior(self):
        # Configuracion de la barra superior
        font_awesome = ctk.CTkFont(family='FontAwesome', size=12)
        
        # Etiquetas de título
        self.labeltitulo = ctk.CTkLabel(self.bsuperior, text='Bienvenido al Registro de Llamadas')
        self.labeltitulo.configure(bg_color='#fff', font=('Roboto', 15), fg_color=color_bsuperior, pady=10, width=16)
        self.labeltitulo.pack(side='left')

        # Botón del menú lateral
        self.button_mlat = ctk.CTkButton(self.bsuperior, text='\uf0c9', font=font_awesome, 
                                        border_width=0, fg_color=color_bsuperior, bg_color='white')
        self.button_mlat.pack(side='left')

        # Etiqueta de información
        self.labeltitulo = ctk.CTkLabel(self.bsuperior, text="servicio@asdfasdf.ex")
        self.labeltitulo.configure(bg_color='#fff', font=('Roboto', 10), fg_color=color_bsuperior, padx=10, width=20)
        self.labeltitulo.pack(side='right')