"""Cifra de Cesar: substituicao por deslocamento fixo no alfabeto."""

from .analise import score_portugues

TAMANHO_ALFABETO = 26


def _deslocar(texto, deslocamento):
    """Move cada letra N posicoes no alfabeto (o 'motor' compartilhado)."""
    resultado = []
    for char in texto:
        if "a" <= char <= "z":
            base = ord("a")
        elif "A" <= char <= "Z":
            base = ord("A")
        else:
            # numeros, espacos, pontuacao passam direto, sem cifrar
            resultado.append(char)
            continue
        # o '%' e o que faz o alfabeto "dar a volta" (z + 1 -> a)
        indice = (ord(char) - base + deslocamento) % TAMANHO_ALFABETO
        resultado.append(chr(base + indice))
    return "".join(resultado)


def cifrar(texto, deslocamento):
    """Cifra o texto deslocando cada letra N posicoes para frente."""
    if not isinstance(texto, str):
        raise TypeError("texto deve ser uma string")
    if not isinstance(deslocamento, int):
        raise TypeError("deslocamento deve ser um numero inteiro")
    return _deslocar(texto, deslocamento)


def decifrar(texto, deslocamento):
    """Decifra: e o mesmo deslocamento, so que ao contrario (negativo)."""
    return cifrar(texto, -deslocamento)


def quebrar(texto, limite=3):
    """Quebra a cifra por forca bruta, SEM conhecer a chave.

    Testa os 26 deslocamentos possiveis e ordena pelo resultado que
    mais se parece com portugues (score baixo = mais parecido).
    """
    if limite < 1 or limite > TAMANHO_ALFABETO:
        raise ValueError("limite deve estar entre 1 e 26")
    candidatos = []
    for chave in range(TAMANHO_ALFABETO):
        tentativa = _deslocar(texto, -chave)
        candidatos.append({
            "chave": chave,
            "texto": tentativa,
            "score": score_portugues(tentativa),
        })
    candidatos.sort(key=lambda item: item["score"])
    return candidatos[:limite]
