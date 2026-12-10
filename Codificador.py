import random
from QuebraCifra import quebracifra
import dicionario


def codificar(palavra):
    resul = ""
    desloc = random.randint(1, 37)
    for letra in palavra:
        if letra in dicionario.pontuacoes or letra.isdigit():
            resul = resul + letra
            continue
        i = dicionario.alfabeto[letra]
        if i < 38:
            i = (i + desloc) % 38
        else:
            i = ((i - 38 + desloc) % 38) + 38
        resul = resul + dicionario.invertido[i]

    return resul



