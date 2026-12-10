from wordfreq import zipf_frequency
import dicionario


def decodificar(palavra, deslocamento):
    tamanho = dicionario.TAMANHO_ALFABETO
    resul = []
    for letra in palavra:
        if letra not in dicionario.alfabeto:
            resul.append(letra)
            continue
        i = dicionario.alfabeto[letra]
        if i < tamanho:
            i = (i - deslocamento) % tamanho
        else:
            i = ((i - tamanho - deslocamento) % tamanho) + tamanho
        resul.append(dicionario.invertido[i])
    return "".join(resul)


def quebracifra(cod):
    def pontuar(texto):
        palavras = texto.split()
        return sum(zipf_frequency(p, "pt") for p in palavras)

    melhor_texto = cod
    melhor_pontuacao = -1.0

    for deslocamento in range(dicionario.TAMANHO_ALFABETO):
        texto = decodificar(cod, deslocamento)
        val = pontuar(texto)
        if val > melhor_pontuacao:
            melhor_pontuacao = val
            melhor_texto = texto

    return melhor_texto

