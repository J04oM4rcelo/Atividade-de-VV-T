from typing import Optional


class ConexaoBanco:
    """
    Simula uma conexão com banco de dados MySQL.
    """

    def __init__(self, host: str, usuario: str, senha: str, banco: str):
        self.host = host
        self.usuario = usuario
        self.senha = senha
        self.banco = banco
        self._conectado = False

    def conectar(self):
        self._conectado = True

    def desconectar(self):
        self._conectado = False

    def esta_conectado(self) -> bool:
        return self._conectado

    def executar_query(self, query: str) -> Optional[list]:
        if not self._conectado:
            raise ConnectionError("Banco de dados não conectado")
        return []


class RepositorioPedidos:
    """
    Repositório responsável por operações de pedidos no banco de dados.
    """

    def __init__(self, conexao: ConexaoBanco):
        self.conexao = conexao

    def buscar_ultimo_numero(self) -> int:
        if not self.conexao.esta_conectado():
            raise ConnectionError("Banco de dados não conectado")

        resultado = self.conexao.executar_query(
            "SELECT MAX(numero) FROM pedidos"
        )

        if not resultado:
            return 0

        return resultado[0]

    def salvar_pedido(self, codigo: str) -> bool:
        if not self.conexao.esta_conectado():
            raise ConnectionError("Banco de dados não conectado")

        self.conexao.executar_query(
            f"INSERT INTO pedidos (codigo) VALUES ('{codigo}')"
        )

        return True