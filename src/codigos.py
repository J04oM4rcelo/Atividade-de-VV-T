import re


PADRAO_PREFIXO = re.compile(r"^[A-Z]{2,5}$")


def gerar_codigo_sequencial(ultimo_numero: int, prefixo: str = "PED") -> str:
    """
    Gera um código sequencial no formato PREFIXO-000001.

    Exemplos:
        gerar_codigo_sequencial(0) -> "PED-000001"
        gerar_codigo_sequencial(42) -> "PED-000043"
        gerar_codigo_sequencial(0, "CLI") -> "CLI-000001"
    """

    if isinstance(ultimo_numero, bool) or not isinstance(ultimo_numero, int):
        raise TypeError("ultimo_numero deve ser um número inteiro")

    if ultimo_numero < 0:
        raise ValueError("ultimo_numero não pode ser negativo")

    if not isinstance(prefixo, str):
        raise TypeError("prefixo deve ser uma string")

    if not PADRAO_PREFIXO.fullmatch(prefixo):
        raise ValueError("prefixo deve ter de 2 a 5 letras maiúsculas")

    proximo_numero = ultimo_numero + 1

    return f"{prefixo}-{proximo_numero:06d}"