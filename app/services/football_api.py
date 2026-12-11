import os
import requests
from dotenv import load_dotenv
from pathlib import Path
from datetime import datetime, timezone
from zoneinfo import ZoneInfo


caminho_env = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(caminho_env)

API_KEY = os.getenv("FOOTBALL_API_KEY")
url = "https://api.football-data.org/v4"


def request(endpoint, parametros=None):

    """Fazendo um requisição da API"""

    if not API_KEY:
        raise ValueError("A chave API não foi encontrada no .env")

    cabecalhos = {

        "X-Auth-Token": API_KEY

    }

    resposta = requests.get(f"{url}/{endpoint}", headers=cabecalhos, params=parametros, timeout=20)

    resposta.raise_for_status()

    return resposta.json()


# Função responsável por requisitar as competições disponíveis.
def search_competitions():
    """Retornar as competições disponíveis"""

    dados = request("competitions")

    return dados.get("competitions", [])


#Função responsvel por requisitar partidas.
def search_matches(code_competitions="BSA"):
    """Requisição das Partidas"""

    data = request(f"competitions/{code_competitions}/matches")

    partidas = data.get("matches", [])

    print(f"Total de partidas encontradas: {len(partidas)}")

    # Obtendo a data e hora atual no fuso horário de São Paulo
    agora = datetime.now(ZoneInfo("America/Sao_Paulo"))
    hoje = agora.date()

    #Listas para armazenar as partidas de acordo com o status
    ao_vivo = []
    partidas_hoje = []
    futuras = []
    finalizadas = []

    #Iterando sobre as partidas e separando-as de acordo com o status
    for partida in partidas:

        data_partida = datetime.fromisoformat(
            partida["utcDate"].replace("Z", "+00:00")
            
        )

        #Convertendo a data da partida para o fuso horário de São Paulo
        data_local = data_partida.astimezone(
            ZoneInfo("America/Sao_Paulo")
    
        )

        status = partida["status"]

        # Separando as partidas de acordo com o status
        if status in ["IN_PLAY", "PAUSED"]:
            ao_vivo.append((data_local, partida))

        elif status in ["SCHEDULED", "TIMED"]:

            if data_local.date() == hoje:
                partidas_hoje.append((data_local, partida))

            elif data_local > agora:
                futuras.append((data_local, partida))

        elif status in "FINISHED":
            finalizadas.append((data_local, partida))

    # Ordenando as listas de partidas
    ao_vivo.sort(key=lambda x: x[0])
    partidas_hoje.sort(key=lambda x: x[0])
    futuras.sort(key=lambda x: x[0])

    #Resultado final das partidas finalizadas, ordenadas por data e hora
    finalizadas.sort(key=lambda x: x[0], reverse=True)

    partidas_ordenadas = (

        ao_vivo + partidas_hoje + futuras + finalizadas


    )



    return [partida for _, partida in partidas_ordenadas[:10]] # Retorna apenas as 6 primeiras partidas ordenadas

