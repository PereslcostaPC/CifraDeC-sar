import random
import dicionario


def codificar(palavra, desloc=None):
    if desloc is None:
        desloc = random.randint(1, dicionario.TAMANHO_ALFABETO - 1)

    tamanho = dicionario.TAMANHO_ALFABETO
    resul = []
    for letra in palavra:
        if letra not in dicionario.alfabeto:
            resul.append(letra)
            continue
        i = dicionario.alfabeto[letra]
        if i < tamanho:
            i = (i + desloc) % tamanho
        else:
            i = ((i - tamanho + desloc) % tamanho) + tamanho
        resul.append(dicionario.invertido[i])

    return "".join(resul)




