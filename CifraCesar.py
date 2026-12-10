
def codificar(palavra, deslocamento):
    i = 0
    resul = ""
    while i < len(palavra):
        if 'a' <= palavra[i] <= 'z':
            base = ord('a')
            resul = resul + chr((ord(palavra[i]) - base + deslocamento) % 26 + base)

        if 'A' <= palavra[i] <= 'Z':
            base = ord('A')
            resul = resul + chr((ord(palavra[i]) - base + deslocamento) % 26 + base)
        i += 1
    return resul

def decodificar(palavra, deslocamento):
    resul = ""
    for i in range (len(palavra)):
            if 'a' <= palavra[i] <= 'z':
                base = ord('a')
                resul = resul + chr((ord(palavra[i]) - base - deslocamento) % 26 + base)
    
            if 'A' <= palavra[i] <= 'Z':
                base = ord('A')
                resul = resul + chr((ord(palavra[i]) - base - deslocamento) % 26 + base)
    
    return resul


pala = str(input("Digite a palavra: "))
desloc = int(input("Digite o deslocamento: "))
escolha = int(input("Digite 1 para codificar ou 2 para decodificar: "))

while (escolha != 1) and (escolha != 2):
    escolha == int(input("Digite 1 para codificar ou 2 para decodificar: "))

if (escolha == 1):
    resul = (codificar(pala, desloc))
else:
    resul = (decodificar(pala, desloc))


print(resul)