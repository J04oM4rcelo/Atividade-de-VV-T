import pytest

from src.codigos import gerar_codigo_sequencial


@pytest.mark.parametrize(
    "ultimo_numero, codigo_esperado",
    [
        (0, "PED-000001"),
        (1, "PED-000002"),
        (42, "PED-000043"),
        (999999, "PED-1000000"),
    ],
)
def test_deve_gerar_codigo_sequencial_com_prefixo_padrao(
    ultimo_numero,
    codigo_esperado,
):
    resultado = gerar_codigo_sequencial(ultimo_numero)

    assert resultado == codigo_esperado


def test_deve_gerar_codigo_com_prefixo_personalizado():
    resultado = gerar_codigo_sequencial(0, "CLI")

    assert resultado == "CLI-000001"


def test_nao_deve_aceitar_numero_negativo():
    with pytest.raises(ValueError):
        gerar_codigo_sequencial(-1)


@pytest.mark.parametrize(
    "valor_invalido",
    [
        "1",
        1.5,
        None,
        True,
    ],
)
def test_nao_deve_aceitar_ultimo_numero_que_nao_seja_inteiro(valor_invalido):
    with pytest.raises(TypeError):
        gerar_codigo_sequencial(valor_invalido)


def test_nao_deve_aceitar_prefixo_que_nao_seja_string():
    with pytest.raises(TypeError):
        gerar_codigo_sequencial(0, 123)


@pytest.mark.parametrize(
    "prefixo_invalido",
    [
        "P",
        "PEDIDO",
        "pedido",
        "P3D",
        "PE D",
        "",
    ],
)
def test_nao_deve_aceitar_prefixo_invalido(prefixo_invalido):
    with pytest.raises(ValueError):
        gerar_codigo_sequencial(0, prefixo_invalido)