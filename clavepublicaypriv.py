from Crypto.PublicKey import RSA

#Ruta fija para guardar las claves generadas
#Estas rutas apuntan a los archivos donde se almacenarán la clave privada y la clave pública en formato PEM.
ruta_privada = r"C:\Users\Leonel\Documents\Programacion\clave_privada.pem"
ruta_publica = r"C:\Users\Leonel\Documents\Programacion\clave_publica.pem"

#Generar un par de claves RSA de 2048 bits
#Se crea una clave privada RSA, desde la cual se puede derivar la clave pública.
key = RSA.generate(2048)

#Guardar la clave privada en un archivo .pem
#Se exporta la clave privada en formato PEM y se escribe en la ruta especificada.
with open(ruta_privada, "wb") as priv_file:
    priv_file.write(key.export_key())

#Guardar la clave pública en un archivo .pem
#Se deriva la clave pública desde la clave privada, se exporta en formato PEM y se guarda.
with open(ruta_publica, "wb") as pub_file:
    pub_file.write(key.publickey().export_key())

#Confirmación de que las claves se han guardado correctamente
print(" Claves guardadas directamente en la ruta especificada.")
