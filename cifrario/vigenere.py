"""Cifra de Vigenere: deslocamento variavel guiado por uma palavra-chave."""

from .analise import normalizar

TAMANHO_ALFABETO = 26


def _preparar_chave(chave):
    """Converte a palavra-chave numa lista de deslocamentos (a-z -> 0-25)."""
    limpa = normalizar(chave)
    if not limpa:
        raise ValueError("a chave precisa conter ao menos uma letra")
    return [ord(c) - ord("a") for c in limpa]


def _processar(texto, chave, sinal):
    """Motor compartilhado: sinal=1 cifra, sinal=-1 decifra."""
    deslocamentos = _preparar_chave(chave)
    resultado = []
    posicao = 0
    for char in texto:
        if "a" <= char <= "z":
            base = ord("a")
        elif "A" <= char <= "Z":
            base = ord("A")
        else:
            resultado.append(char)
            continue
        # a chave "repete em loop" por causa do modulo aqui:
        deslocamento = deslocamentos[posicao % len(deslocamentos)] * sinal
        indice = (ord(char) - base + deslocamento) % TAMANHO_ALFABETO
        resultado.append(chr(base + indice))
        posicao += 1
    return "".join(resultado)


def cifrar(texto, chave):
    """Cifra o texto usando a palavra-chave informada."""
    return _processar(texto, chave, 1)


def decifrar(texto, chave):
    """Decifra o texto usando a mesma palavra-chave da cifragem."""
    return _processar(texto, chave, -1)
