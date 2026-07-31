# cifrario

Biblioteca Python com cifras classicas e ferramentas de criptoanalise.

## Funcionalidades

- Cifra de Cesar (cifrar, decifrar e quebrar por forca bruta)
- Cifra de Vigenere (cifrar e decifrar)
- Cifra Atbash (cifrar/decifrar, e simetrica)
- Analise de frequencia de letras em um texto

## Requisitos

- Python 3.8 ou superior

## Instalacao

Clone o repositorio:

    git clone https://github.com/SEU_USUARIO/cifrario.git

Entre na pasta do projeto:

    cd cifrario

Instale a biblioteca:

    pip install .

## Como utilizar

### Cifra de Cesar

    from cifrario import cifrar_cesar, decifrar_cesar

    texto = cifrar_cesar("Ataque ao amanhecer", 7)
    original = decifrar_cesar(texto, 7)

### Quebrando Cesar sem saber a chave

    from cifrario import quebrar_cesar

    candidatos = quebrar_cesar("Hahxbl hv hthuoljly", limite=3)
    for c in candidatos:
        print(c["chave"], c["score"], c["texto"])

### Cifra de Vigenere

    from cifrario import cifrar_vigenere, decifrar_vigenere

    texto = cifrar_vigenere("Reuniao as dez horas", "sol")
    original = decifrar_vigenere(texto, "sol")

### Cifra Atbash

    from cifrario import cifrar_atbash, decifrar_atbash

    texto = cifrar_atbash("Ola Mundo")
    original = decifrar_atbash(texto)

### Analise de frequencia

    from cifrario import frequencia

    print(frequencia("Ola Mundo"))

## Como funciona a quebra de cifra (criptoanalise)

A funcao quebrar_cesar nao recebe a chave — ela descobre a chave sozinha.
A logica se baseia em um principio classico de criptoanalise: em qualquer
lingua, algumas letras aparecem com muito mais frequencia que outras. Em
portugues, por exemplo, a, e e o sao extremamente comuns, enquanto k, w e
y sao raras.

O processo funciona assim:

1. A Cifra de Cesar so tem 26 chaves possiveis (0 a 25), entao o
   algoritmo testa todas elas, gerando 26 textos candidatos.
2. Cada candidato e comparado com a distribuicao normal de letras do
   portugues, usando um teste estatistico chamado qui-quadrado. Esse
   teste mede o quanto a frequencia de letras do candidato se afasta da
   frequencia esperada em um texto real em portugues.
3. Quanto menor o score qui-quadrado, mais o texto se parece com
   portugues de verdade — e o candidato com o menor score e, com alta
   probabilidade, o texto original decifrado corretamente.

Essa tecnica funciona porque a Cifra de Cesar e uma cifra de substituicao
simples: ela desloca as letras, mas nao muda o padrao de frequencia entre
elas. Se e era a letra mais comum no texto original, a letra que
substituiu o e sera a mais comum no texto cifrado tambem — so muda a
identidade da letra, nao a forma da distribuicao. E exatamente esse padrao
que a analise de frequencia detecta.

## Funcoes disponiveis

- cifrar_cesar(texto, deslocamento)
- decifrar_cesar(texto, deslocamento)
- quebrar_cesar(texto, limite=3)
- cifrar_vigenere(texto, chave)
- decifrar_vigenere(texto, chave)
- cifrar_atbash(texto)
- decifrar_atbash(texto)
- frequencia(texto)
- score_portugues(texto)

## Executar o exemplo

    python3 exemplo.py

## Autor

Filipe Sousa
