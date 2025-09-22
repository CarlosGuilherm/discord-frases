import requests
import random
import os
import time
from datetime import datetime
tokenzz = "Authorization.txt"
with open(tokenzz, "r", encoding="utf-8") as tokkn:
    Authorization = tokkn.read()
    
print("""             DC FRASES             """)

channelid = input("\n\n[+] ID do canal >> ")
tempo = input("\n\n[+] insira o tempo de repetição, em segundos: ")
tempo = float(tempo)


while True:
    agora = datetime.now()
    horario_formatado = agora.strftime("%H:%M:%S")
    
    arquivo = "frases.txt"
    with open(arquivo, "r", encoding="utf-8") as file:
        frases = file.readlines()
    frase_aleatoria = random.choice(frases).strip()

    def gerar_numero_semelhante():
        numero_digitos = len("1332755789877608448")
        
        numero = random.randint(10**(numero_digitos-1), 10**numero_digitos - 1)
        
        return numero

    numero_gerado = gerar_numero_semelhante()

    url = "https://discord.com/api/v9/channels/"+ channelid +"/messages"

    payload = {
        "mobile_network_type": "unknown",
        "content": frase_aleatoria,
        "nonce": numero_gerado,
        "tts": "false",
        "flags": 0
    }
    headers = {
        "cookie": "__dcfduid=be7f6118cb9a11efa51c12e67290c266; __sdcfduid=be7f6118cb9a11efa51c12e67290c266c8406e69ebcadcfbff2f759cc7d7b8b6cae2d44e8b6545fde7c96a833372ebf6; __cfruid=2c5fe3695b1dc695c9fa7cba07d5183027746fa0-1737823761; _cfuvid=0f9EMcKwXpGQ26fZnZi49HtvEbL6ds._kaAgxbuVpmQ-1737823761136-0.0.1.1-604800000",
        "Content-Type": "application/json",
        "User-Agent": "insomnia/10.3.0",
        "Authorization": Authorization
    }

    response = requests.request("POST", url, json=payload, headers=headers)

    print(response.text)
    print("\n", horario_formatado)
    time.sleep(tempo)
