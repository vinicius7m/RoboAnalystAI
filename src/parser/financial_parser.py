import re
from loguru import logger

def extract_financial_data(text: str) -> dict:
    """
    Extrai dados financeiros básicos de um texto.
    """
    logger.info("Iniciando extração de dados financeiros...")

    # Remove múltiplos espaços e quebras
    text = re.sub(r'\s+', ' ', text)

    # Expressões para identificar indicadores comuns
    patterns = {
        "lucro_liquido": r"lucro líquido(?: ajustado)?[^\d]*([\d,.]+)\s*(?:bilh|milh)?",
        "receita": r"receita(?: líquida| total)?[^\d]*([\d,.]+)\s*(?:bilh|milh)?",
        "patrimonio_liquido": r"patrimônio líquido[^\d]*([\d,.]+)\s*(?:bilh|milh)?",
        "roe": r"ROE[^\d]*([\d,.]+)\s*%",
        "roa": r"ROA[^\d]*([\d,.]+)\s*%",
    }

    extracted = {}

    for key, pattern in patterns.items():
        match = re.search(pattern, text, re.IGNORECASE)
        if match:
            extracted[key] = match.group(1)
    
    logger.success(f"Indicadores encontrados: {list(extracted.keys())}")
    return extracted or {"mensagem": "Nenhum indicador encontrado no texto."}
