from wordfreq import zipf_frequency
import dicionario

def quebracifra(cod):
    def pontuar (texto):
        palavras = texto.split()
        return sum(zipf_frequency(p, "pt") for p in palavras)


    def decodificar(palavra, deslocamento):
        resul = ""
        for letra in palavra:
            if letra in dicionario.pontuacoes or letra.isdigit():
                resul = resul + letra
                continue
            i = dicionario.alfabeto[letra]
            i = dicionario.alfabeto[letra]
            if i < 38:
                i = (i - deslocamento) % 38
            else:
                i = ((i - 38 - deslocamento) % 38) + 38
            resul = resul + dicionario.invertido[i]
        return resul

    point = []
    i = 1
    while i < 76:
        texto = decodificar(cod, i)
        val = pontuar(texto)
        point.append(val)
        i += 1

    indice = point.index(max(point))
    decod = decodificar(cod, indice + 1)

    return decod
