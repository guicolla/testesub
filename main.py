"""
Desafio 4: Pipeline Completo de Dados
Solução alternativa - COM FUNÇÕES (mais organizada)
"""

import requests
import csv
import json
from datetime import datetime


# ==========================================
# ETAPA 1: CONSUMIR API
# ==========================================
def etapa1_consumir_api(latitude, longitude, dias):
    """
    Consome API Open-Meteo e retorna dados JSON.
    
    Args:
        latitude (float): Latitude da localização
        longitude (float): Longitude da localização
        dias (int): Número de dias de previsão
    
    Returns:
        dict: Dados JSON da API
    """
    print("\n[1/6] Consumindo API...")
    
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "hourly": "temperature_2m,relative_humidity_2m",
        "timezone": "America/Sao_Paulo",
        "forecast_days": dias
    }
    
    response = requests.get(url, params=params, timeout=10)
    
    if response.status_code == 200:
        print(f"✅ API respondeu com sucesso")
        return response.json()
    else:
        raise Exception(f"Erro HTTP: {response.status_code}")


# ==========================================
# ETAPA 2: PROCESSAR JSON
# ==========================================
def etapa2_processar_json(dados_api):
    """
    Extrai dados relevantes do JSON.
    
    Args:
        dados_api (dict): Dados brutos da API
    
    Returns:
        tuple: (horarios, temperaturas, umidades)
    """
    print("[2/6] Processando JSON...")
    
    horarios = dados_api['hourly']['time']
    temperaturas = dados_api['hourly']['temperature_2m']
    umidades = dados_api['hourly']['relative_humidity_2m']
    
    print(f"✅ {len(horarios)} registros extraídos")
    
    return horarios, temperaturas, umidades


# ==========================================
# ETAPA 3: SALVAR CSV
# ==========================================
def etapa3_salvar_csv(horarios, temperaturas, umidades, nome_arquivo):
    """
    Salva dados em arquivo CSV.
    
    Args:
        horarios (list): Lista de timestamps
        temperaturas (list): Lista de temperaturas
        umidades (list): Lista de umidades
        nome_arquivo (str): Nome do arquivo CSV
    """
    print("[3/6] Salvando CSV...")
    
    with open(nome_arquivo, 'w', newline='', encoding='utf-8') as arquivo:
        writer = csv.writer(arquivo)
        writer.writerow(['data_hora', 'temperatura', 'umidade'])
        
        for i in range(len(horarios)):
            writer.writerow([horarios[i], temperaturas[i], umidades[i]])
    
    print(f"✅ {len(horarios)} linhas escritas em '{nome_arquivo}'")


# ==========================================
# ETAPA 4: LER CSV
# ==========================================
def etapa4_ler_csv(nome_arquivo):
    """
    Lê dados do arquivo CSV.
    
    Args:
        nome_arquivo (str): Nome do arquivo CSV
    
    Returns:
        list: Lista de dicionários com os dados
    """
    print("[4/6] Lendo CSV...")
    
    registros = []
    
    with open(nome_arquivo, 'r', encoding='utf-8') as arquivo:
        reader = csv.DictReader(arquivo)
        for linha in reader:
            registros.append(linha)
    
    print(f"✅ {len(registros)} registros carregados")
    
    return registros


# ==========================================
# ETAPA 5: CALCULAR ESTATÍSTICAS
# ==========================================
def etapa5_calcular_estatisticas(registros):
    """
    Calcula estatísticas dos dados.
    
    Args:
        registros (list): Lista de registros do CSV
    
    Returns:
        dict: Estatísticas calculadas
    """
    print("[5/6] Calculando estatísticas...")
    
    temps = [float(r['temperatura']) for r in registros]
    umids = [float(r['umidade']) for r in registros]
    
    estatisticas = {
        "temperatura": {
            "minima": min(temps),
            "maxima": max(temps),
            "media": round(sum(temps) / len(temps), 1)
        },
        "umidade": {
            "minima": min(umids),
            "maxima": max(umids),
            "media": round(sum(umids) / len(umids), 1)
        },
        "total_registros": len(registros)
    }
    
    print("✅ Estatísticas calculadas")
    
    return estatisticas


# ==========================================
# ETAPA 6: GERAR RELATÓRIO
# ==========================================
def etapa6_gerar_relatorio(estatisticas, nome_arquivo):
    """
    Gera relatório final em JSON.
    
    Args:
        estatisticas (dict): Estatísticas calculadas
        nome_arquivo (str): Nome do arquivo de relatório
    """
    print("[6/6] Gerando relatório...")
    
    relatorio = {
        "gerado_em": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "fonte": "Open-Meteo API",
        "estatisticas": estatisticas
    }
    
    with open(nome_arquivo, 'w', encoding='utf-8') as arquivo:
        json.dump(relatorio, arquivo, indent=2, ensure_ascii=False)
    
    print(f"✅ Relatório salvo em '{nome_arquivo}'")


# ==========================================
# FUNÇÃO PRINCIPAL (PIPELINE)
# ==========================================
def executar_pipeline():
    """
    Executa o pipeline completo.
    """
    print("="*60)
    print("  PIPELINE COMPLETO DE DADOS")
    print("="*60)
    
    try:
        # Configuração
        latitude = -23.5505
        longitude = -46.6333
        dias = 3
        
        # Executar etapas
        dados_api = etapa1_consumir_api(latitude, longitude, dias)
        
        horarios, temperaturas, umidades = etapa2_processar_json(dados_api)
        
        etapa3_salvar_csv(horarios, temperaturas, umidades, 'dados_clima.csv')
        
        registros = etapa4_ler_csv('dados_clima.csv')
        
        estatisticas = etapa5_calcular_estatisticas(registros)
        
        etapa6_gerar_relatorio(estatisticas, 'relatorio_clima.json')
        
        print("\n" + "="*60)
        print("✅ PIPELINE CONCLUÍDO COM SUCESSO!")
        print("="*60)
        
    except Exception as e:
        print(f"\n❌ Erro no pipeline: {e}")
        return False
    
    return True


# ==========================================
# EXECUTAR
# ==========================================
if __name__ == "__main__":
    sucesso = executar_pipeline()
    
    if not sucesso:
        exit(1)
