def centrar_root(root, app_ancho, app_largo):
    panta_ancho = root.winfo_screenwidth()
    panta_largo = root.winfo_screenheight()
    x = int((panta_ancho/2) - (app_ancho/2))
    y = int((panta_largo/2) - (app_largo/2))
    return root.geometry(f'{app_ancho}x{app_largo}+{x}+{y}')