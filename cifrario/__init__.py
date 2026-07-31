"""cifrario - cifras classicas e criptoanalise em Python puro."""

from .cesar import cifrar as cifrar_cesar
from .cesar import decifrar as decifrar_cesar
from .cesar import quebrar as quebrar_cesar
from .vigenere import cifrar as cifrar_vigenere
from .vigenere import decifrar as decifrar_vigenere
from .atbash import cifrar as cifrar_atbash
from .atbash import decifrar as decifrar_atbash
from .analise import frequencia, score_portugues

__version__ = "1.0.0"

__all__ = [
    "cifrar_cesar",
    "decifrar_cesar",
    "quebrar_cesar",
    "cifrar_vigenere",
    "decifrar_vigenere",
    "cifrar_atbash",
    "decifrar_atbash",
    "frequencia",
    "score_portugues",
]
