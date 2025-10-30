import customtkinter as ctk
import tkinter
from PIL import Image, ImageTk

class CallCenter(ctk.CTk):            # Clase con la que se trabajará
    
    def __init__(self):
        super().__init__()
        self.geometry('600x600')                # Tamaño predeterminado de la pantalla
        self.title("Registro Call Center")      # Nombre del programa
        self._set_appearance_mode("dark")       # Apariencia de la ventana que por default sigue la del sistema
        self.iconbitmap('C:/Portafolio/regcallcenter/images/tlf_dark.ico')  # Imagen predeterminada del sistema

        # Widget
        self.valor = 1
        self.image_theme = ctk.CTkImage(light_image=Image.open('C:/Portafolio/regcallcenter/images/luna.png'),
                                          dark_image=Image.open('C:/Portafolio/regcallcenter/images/sol.png'),
                                          size=(20, 20))
        
        """self.logo = ctk.CTkImage(light_image=Image.open(''),
                                 dark_image=Image.open(''),
                                 size=(20,20))"""
        
        
        
        self.buttontheme = ctk.CTkButton(self, image=self.image_theme, command=self.button_click, text='', width=25)
        self.buttontheme.place(relx=1, anchor=tkinter.NE)   # Place para que ajuste al tamaño de ventana

    # Métodos de clase
    def button_click(self):
        if self.valor == 1:
            self._set_appearance_mode('light')
            self.valor = 0
            self.image_theme = ctk.CTkImage(light_image=Image.open('C:/Portafolio/regcallcenter/images/luna.png'),
                                          size=(20, 20))
            self.buttontheme = ctk.CTkButton(self, image=self.image_theme, command=self.button_click, text='', width=25)
            self.buttontheme.place(relx=1, anchor=tkinter.NE)
            self.iconbitmap('C:/Portafolio/regcallcenter/images/tlf_light.ico')
        else:
            self._set_appearance_mode('dark')
            self.valor = 1
            self.image_theme = ctk.CTkImage(dark_image=Image.open('C:/Portafolio/regcallcenter/images/sol.png'),
                                          size=(20, 20))
            self.buttontheme = ctk.CTkButton(self, image=self.image_theme, command=self.button_click, text='', width=25)
            self.buttontheme.place(relx=1, anchor=tkinter.NE)
            self.iconbitmap('C:/Portafolio/regcallcenter/images/tlf_dark.ico')

app = CallCenter()
app.mainloop()