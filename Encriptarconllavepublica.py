from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import base64

def cargar_clave_publica(ruta_archivo):
    """
    Carga una clave pública RSA desde un archivo PEM.

    Parámetros:
        ruta_archivo (str): Ruta del archivo que contiene la clave pública en formato PEM.

    Retorna:
        RSA.RsaKey: Objeto de clave pública RSA.
    """
    with open(ruta_archivo, 'rb') as f:
        clave = RSA.import_key(f.read())
    return clave

def encriptar_texto(texto, clave_publica):
    """
    Encripta un texto utilizando una clave pública RSA y el esquema PKCS1_OAEP.

    Parámetros:
        texto (str): Texto plano que se desea encriptar.
        clave_publica (RSA.RsaKey): Clave pública RSA utilizada para la encriptación.

    Retorna:
        str: Texto encriptado codificado en base64.
    """
    cipher = PKCS1_OAEP.new(clave_publica)
    texto_encriptado = cipher.encrypt(texto.encode('utf-8'))
    return base64.b64encode(texto_encriptado).decode('utf-8')

if __name__ == "__main__":
    """
    Punto de entrada del programa. Solicita al usuario un texto, carga la clave pública RSA
    desde un archivo, encripta el texto y muestra el resultado codificado en base64.
    """
    ruta_clave = r"C:\Users\Leonel\Documents\Programacion\clave_publica.pem"
    mensaje = input("Ingresa el texto a encriptar: ")

    clave_pub = cargar_clave_publica(ruta_clave)
    resultado = encriptar_texto(mensaje, clave_pub)

    print("\n Texto encriptado (base64):")
    print(resultado)
