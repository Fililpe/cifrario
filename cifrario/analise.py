"""Ferramentas de criptoanalise: frequencia de letras e aderencia ao portugues."""

import unicodedata

# Frequencia percentual aproximada de cada letra na lingua portuguesa
FREQUENCIA_PT = {
    "a": 14.63, "b": 1.04, "c": 3.88, "d": 4.99, "e": 12.57, "f": 1.02,
    "g": 1.30, "h": 1.28, "i": 6.18, "j": 0.40, "k": 0.02, "l": 2.78,
    "m": 4.74, "n": 5.05, "o": 10.73, "p": 2.52, "q": 1.20, "r": 6.53,
    "s": 7.81, "t": 4.34, "u": 4.63, "v": 1.67, "w": 0.01, "x": 0.21,
    "y": 0.01, "z": 0.47,
}


def normalizar(texto):
    """Remove acentos, pontuacao e espacos. Retorna apenas letras minusculas."""
    decomposto = unicodedata.normalize("NFD", texto)
    sem_acento = "".join(c for c in decomposto if unicodedata.category(c) != "Mn")
    return "".join(c for c in sem_acento.lower() if "a" <= c <= "z")


def frequencia(texto):
    """Retorna a frequencia percentual de cada letra, da mais comum pra menos."""
    limpo = normalizar(texto)
    total = len(limpo)
    if total == 0:
        return {}
    contagem = {}
    for letra in limpo:
        contagem[letra] = contagem.get(letra, 0) + 1
    ordenado = sorted(contagem.items(), key=lambda item: item[1], reverse=True)
    return {letra: round(qtd * 100 / total, 2) for letra, qtd in ordenado}


def score_portugues(texto):
    """Compara o texto com a distribuicao normal do portugues (qui-quadrado).

    Quanto MENOR o valor retornado, mais o texto se parece com portugues.
    """
    limpo = normalizar(texto)
    total = len(limpo)
    if total == 0:
        return float("inf")
    contagem = {letra: 0 for letra in FREQUENCIA_PT}
    for letra in limpo:
        contagem[letra] += 1
    score = 0.0
    for letra, esperado_pct in FREQUENCIA_PT.items():
        esperado = total * esperado_pct / 100
        if esperado > 0:
            score += (contagem[letra] - esperado) ** 2 / esperado
    return round(score, 2)
