from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP
import base64

def cargar_clave_privada(ruta_archivo):
    """
    Carga una clave privada RSA desde un archivo PEM.

    Parámetros:
        ruta_archivo (str): Ruta del archivo que contiene la clave privada en formato PEM.

    Retorna:
        RSA.RsaKey: Objeto de clave privada RSA.
    """
    with open(ruta_archivo, 'rb') as f:
        clave = RSA.import_key(f.read())
    return clave

def desencriptar_texto(texto_base64, clave_privada):
    """
    Desencripta un texto codificado en base64 utilizando una clave privada RSA y el esquema PKCS1_OAEP.

    Parámetros:
        texto_base64 (str): Texto encriptado codificado en base64.
        clave_privada (RSA.RsaKey): Clave privada RSA utilizada para la desencriptación.

    Retorna:
        str: Texto desencriptado en formato UTF-8.
    """
    cipher = PKCS1_OAEP.new(clave_privada)
    datos_encriptados = base64.b64decode(texto_base64)
    texto_desencriptado = cipher.decrypt(datos_encriptados)
    return texto_desencriptado.decode('utf-8')

if __name__ == "__main__":
    """
    Punto de entrada del programa. Solicita al usuario un texto encriptado en base64,
    carga la clave privada RSA desde un archivo, desencripta el texto y muestra el resultado.
    """
    ruta_clave = r"C:\Users\Leonel\Documents\Programacion\clave_privada.pem"
    texto_encriptado = input("Pega el texto encriptado (base64): ")

    clave_priv = cargar_clave_privada(ruta_clave)
    resultado = desencriptar_texto(texto_encriptado, clave_priv)

    print("\n Texto desencriptado:")
    print(resultado)
