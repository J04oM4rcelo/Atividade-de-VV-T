import pytest
from unittest.mock import MagicMock, patch

from src.banco import ConexaoBanco, RepositorioPedidos


# ─────────────────────────────────────────
# Fixtures
# ─────────────────────────────────────────

@pytest.fixture
def conexao_mock():
    mock = MagicMock(spec=ConexaoBanco)
    mock.esta_conectado.return_value = True
    return mock


@pytest.fixture
def repositorio(conexao_mock):
    return RepositorioPedidos(conexao_mock)


@pytest.fixture
def conexao_real():
    conexao = ConexaoBanco(
        host="localhost",
        usuario="root",
        senha="root",
        banco="app_test",
    )
    conexao.conectar()
    yield conexao
    conexao.desconectar()


# ─────────────────────────────────────────
# Testes de ConexaoBanco
# ─────────────────────────────────────────

def test_deve_iniciar_desconectado():
    conexao = ConexaoBanco("localhost", "root", "root", "app_test")

    assert conexao.esta_conectado() is False


def test_deve_conectar():
    conexao = ConexaoBanco("localhost", "root", "root", "app_test")
    conexao.conectar()

    assert conexao.esta_conectado() is True


def test_deve_desconectar(conexao_real):
    conexao_real.desconectar()

    assert conexao_real.esta_conectado() is False


def test_nao_deve_executar_query_sem_conexao():
    conexao = ConexaoBanco("localhost", "root", "root", "app_test")

    with pytest.raises(ConnectionError):
        conexao.executar_query("SELECT 1")


def test_deve_executar_query_com_conexao(conexao_real):
    resultado = conexao_real.executar_query("SELECT 1")

    assert isinstance(resultado, list)


# ─────────────────────────────────────────
# Testes de RepositorioPedidos com Mock
# ─────────────────────────────────────────

def test_deve_retornar_zero_quando_nao_houver_pedidos(
    repositorio,
    conexao_mock,
):
    conexao_mock.executar_query.return_value = []

    resultado = repositorio.buscar_ultimo_numero()

    assert resultado == 0


def test_deve_retornar_ultimo_numero_quando_houver_pedidos(
    repositorio,
    conexao_mock,
):
    conexao_mock.executar_query.return_value = [42]

    resultado = repositorio.buscar_ultimo_numero()

    assert resultado == 42


def test_deve_salvar_pedido_com_sucesso(repositorio, conexao_mock):
    resultado = repositorio.salvar_pedido("PED-000001")

    assert resultado is True
    conexao_mock.executar_query.assert_called_once()


def test_nao_deve_buscar_sem_conexao(conexao_mock):
    conexao_mock.esta_conectado.return_value = False
    repositorio = RepositorioPedidos(conexao_mock)

    with pytest.raises(ConnectionError):
        repositorio.buscar_ultimo_numero()


def test_nao_deve_salvar_sem_conexao(conexao_mock):
    conexao_mock.esta_conectado.return_value = False
    repositorio = RepositorioPedidos(conexao_mock)

    with pytest.raises(ConnectionError):
        repositorio.salvar_pedido("PED-000001")