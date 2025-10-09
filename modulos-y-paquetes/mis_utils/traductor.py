TRADUCCIONES = {
    "es": {
        "hola": "hola",
        "adios": "adios",
    },
    "en": {
        "hola": "hello",
        "adios": "bye",
    },
    "it": {
        "hola": "ciao",
        "adios": "ciao",
    }
}

def traducir(texto, lang = "es"):
    if lang not in TRADUCCIONES:
        return "No tenemos traducciones para ese lenguaje"

    if texto.lower() not in TRADUCCIONES[lang]:
        return "No tenemos la traducción que pides"

    return TRADUCCIONES[lang][texto.lower()]

# print(traducir("Hola", "en"))