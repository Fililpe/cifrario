"""Demonstracao de uso da biblioteca cifrario."""

from cifrario import (
    cifrar_cesar,
    decifrar_cesar,
    quebrar_cesar,
    cifrar_vigenere,
    decifrar_vigenere,
    cifrar_atbash,
    decifrar_atbash,
    frequencia,
)

print("=" * 50)
print("1. CIFRA DE CESAR")
print("=" * 50)
mensagem = "Ataque ao amanhecer"
chave = 7
cifrado = cifrar_cesar(mensagem, chave)
print(f"Original : {mensagem}")
print(f"Cifrado  : {cifrado}")
print(f"Decifrado: {decifrar_cesar(cifrado, chave)}")

print()
print("=" * 50)
print("2. QUEBRANDO CESAR SEM SABER A CHAVE")
print("=" * 50)
candidatos = quebrar_cesar(cifrado, limite=3)
for c in candidatos:
    print(f"chave={c['chave']:2d}  score={c['score']:8.2f}  texto={c['texto']}")

print()
print("=" * 50)
print("3. CIFRA DE VIGENERE")
print("=" * 50)
mensagem2 = "Reuniao as dez horas"
chave2 = "sol"
cifrado2 = cifrar_vigenere(mensagem2, chave2)
print(f"Original : {mensagem2}")
print(f"Cifrado  : {cifrado2}")
print(f"Decifrado: {decifrar_vigenere(cifrado2, chave2)}")

print()
print("=" * 50)
print("4. CIFRA ATBASH")
print("=" * 50)
mensagem3 = "Ola Mundo"
cifrado3 = cifrar_atbash(mensagem3)
print(f"Original : {mensagem3}")
print(f"Cifrado  : {cifrado3}")
print(f"Decifrado: {decifrar_atbash(cifrado3)}")

print()
print("=" * 50)
print("5. ANALISE DE FREQUENCIA")
print("=" * 50)
freq = frequencia(mensagem)
for letra, pct in freq.items():
    print(f"{letra}: {pct}%")
