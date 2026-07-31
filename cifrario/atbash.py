"""Cifra Atbash: espelha o alfabeto (A<->Z, B<->Y, C<->X...).

E uma cifra simetrica: aplicar duas vezes devolve o texto original.
"""


def cifrar(texto):
    """Espelha cada letra do texto no alfabeto invertido."""
    resultado = []
    for char in texto:
        if "a" <= char <= "z":
            resultado.append(chr(ord("z") - (ord(char) - ord("a"))))
        elif "A" <= char <= "Z":
            resultado.append(chr(ord("Z") - (ord(char) - ord("A"))))
        else:
            resultado.append(char)
    return "".join(resultado)


def decifrar(texto):
    """Atbash e simetrica, entao decifrar e o mesmo que cifrar."""
    return cifrar(texto)
