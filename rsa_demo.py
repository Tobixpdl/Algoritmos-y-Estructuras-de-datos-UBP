import math


class RSADemo:
    """
    Implementa una versión demostrativa del algoritmo RSA.

    La clase no usa una librería externa de criptografía porque su objetivo es
    mostrar de manera simple cómo se generan claves, cómo se cifra y cómo se
    descifra un texto usando operaciones matemáticas básicas.
    """

    def __init__(self, p=61, q=53):
        """
        Inicializa los valores principales del algoritmo RSA.

        Parámetros:
        p: primer número primo usado para generar las claves.
        q: segundo número primo usado para generar las claves.
        """
        self.p = p
        self.q = q

        self.n = p * q
        self.phi = (p - 1) * (q - 1)

        self.e = self.elegir_e()
        self.d = self.inverso_modular(self.e, self.phi)

    def elegir_e(self):
        """
        Elige el exponente público e para RSA.

        El valor elegido debe ser coprimo con phi, es decir, su máximo común divisor
        con phi debe ser 1.

        Retorna:
        El valor de e encontrado, o None si no se encuentra un valor válido.
        """
        e = 3

        while e < self.phi:
            if math.gcd(e, self.phi) == 1:
                return e
            e += 2

        return None

    def inverso_modular(self, e, phi):
        """
        Calcula el inverso modular de e respecto de phi.

        Busca un valor d que cumpla que (e * d) % phi sea igual a 1.

        Parámetros:
        e: exponente público.
        phi: función phi de Euler calculada con p y q.

        Retorna:
        El valor de d, o None si no se encuentra inverso modular.
        """
        for d in range(1, phi):
            if (e * d) % phi == 1:
                return d

        return None

    def obtener_clave_publica(self):
        """
        Devuelve la clave pública generada.

        Retorna:
        Una tupla formada por e y n.
        """
        return self.e, self.n

    def obtener_clave_privada(self):
        """
        Devuelve la clave privada generada.

        Retorna:
        Una tupla formada por d y n.
        """
        return self.d, self.n

    def encriptar(self, texto):
        """
        Encripta un texto carácter por carácter usando la clave pública.

        Parámetros:
        texto: cadena de texto que se desea cifrar.

        Retorna:
        Una lista de números que representan el texto cifrado.
        """
        texto_encriptado = []

        for caracter in texto:
            numero = ord(caracter)
            cifrado = pow(numero, self.e, self.n)
            texto_encriptado.append(cifrado)

        return texto_encriptado

    def desencriptar(self, texto_encriptado):
        """
        Desencripta una lista de números usando la clave privada.

        Parámetros:
        texto_encriptado: lista de números generados por el método encriptar.

        Retorna:
        El texto original reconstruido carácter por carácter.
        """
        texto_original = ""

        for numero_cifrado in texto_encriptado:
            numero_original = pow(numero_cifrado, self.d, self.n)
            caracter = chr(numero_original)
            texto_original += caracter

        return texto_original
