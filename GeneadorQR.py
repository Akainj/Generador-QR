import qrcode

def crear_generador_qr(datos, nombre_archivo):
    qr = qrcode.QRCode(
        version=1, 
        error_correction=qrcode.constants.ERROR_CORRECT_H, 
        box_size=10,
        border=4, 
    )

    qr.add_data(datos)
    qr.make(fit=True) 
    imagen = qr.make_image(fill_color="black", back_color="white")
    imagen.save(nombre_archivo)
    print(f"¡QR personalizado guardado como '{nombre_archivo}'!")

if __name__ == "__main__":
    mi_enlace = "https://github.com/Akainj?tab=repositories"
    nombre_salida = "mi_portafolio_qr.png"
    
    crear_generador_qr(mi_enlace, nombre_salida)