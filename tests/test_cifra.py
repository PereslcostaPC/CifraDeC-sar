import sys
import types
import unittest

import dicionario
from Codificador import codificar

try:
    import wordfreq  # noqa: F401
except ImportError:
    _mock_wordfreq = types.ModuleType("wordfreq")
    _VOCAB_PT = {
        "olá": 5.5,
        "mundo": 5.8,
        "cifra": 4.2,
        "de": 7.5,
        "césar": 4.5,
        "em": 7.2,
        "português": 5.0,
        "coração": 5.3,
        "ação": 5.6,
        "você": 6.4,
        "está": 6.5,
        "bem": 6.2,
        "o": 7.6,
        "rato": 4.4,
        "roeu": 3.5,
        "a": 7.5,
        "roupa": 5.0,
        "do": 7.3,
        "rei": 5.2,
        "roma": 5.1,
    }

    def _fake_zipf_frequency(word, lang):
        limpa = word.strip(".,;:?!-–—()[]{}\"'/*@#%$").lower()
        return _VOCAB_PT.get(limpa, 0.0)

    _mock_wordfreq.zipf_frequency = _fake_zipf_frequency
    sys.modules["wordfreq"] = _mock_wordfreq

from QuebraCifra import decodificar, quebracifra


class TestCifraDeCesar(unittest.TestCase):
    def test_dicionario_consistencia(self):
        self.assertEqual(dicionario.TAMANHO_ALFABETO, 38)
        self.assertEqual(len(dicionario.alfabeto), 76)
        self.assertEqual(len(dicionario.invertido), 76)
        for letra, idx in dicionario.alfabeto.items():
            self.assertEqual(dicionario.invertido[idx], letra)

    def test_codificar_e_decodificar_roundtrip(self):
        texto = "Olá, Mundo! Ação & Coração 123 (teste@exemplo.com)"
        for desloc in range(dicionario.TAMANHO_ALFABETO):
            cifrado = codificar(texto, desloc=desloc)
            self.assertEqual(decodificar(cifrado, desloc), texto)

    def test_preserva_caracteres_fora_do_alfabeto(self):
        texto = "12345 @#$%&*_=+\t\n🚀"
        self.assertEqual(codificar(texto, desloc=7), texto)
        self.assertEqual(decodificar(texto, 7), texto)

    def test_preserva_maiusculas_e_minusculas(self):
        cifrado = codificar("AbCçÇ", desloc=3)
        self.assertTrue(cifrado[0].isupper())
        self.assertTrue(cifrado[1].islower())
        self.assertTrue(cifrado[2].isupper())
        self.assertTrue(cifrado[3].islower())
        self.assertTrue(cifrado[4].isupper())

    def test_codificar_deslocamento_aleatorio(self):
        texto = "Cifra de César em Português"
        cifrado = codificar(texto)
        self.assertNotEqual(cifrado, texto)
        self.assertEqual(len(cifrado), len(texto))

    def test_quebracifra_recupera_texto_original(self):
        texto = "O rato roeu a roupa do rei de Roma."
        cifrado = codificar(texto, desloc=13)
        self.assertEqual(quebracifra(cifrado), texto)

    def test_quebracifra_texto_com_acentos_e_simbolos(self):
        texto = "Olá, você está bem? Coração & Ação!"
        cifrado = codificar(texto, desloc=25)
        self.assertEqual(quebracifra(cifrado), texto)

    def test_quebracifra_texto_sem_deslocamento(self):
        texto = "Olá mundo, você está bem?"
        self.assertEqual(quebracifra(texto), texto)


if __name__ == "__main__":
    unittest.main()
