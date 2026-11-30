from datetime import datetime
from pedidos.observador import Observador


class NotificadorLog(Observador):
    def __init__(self):
        self.__historico: list[str] = []

    @property
    def historico(self) -> list[str]:
        return list(self.__historico)

    def atualizar(self, pedido) -> str:
        horario = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
        registro = (
            f"[{horario}] Pedido #{pedido.codigo} | "
            f"Cliente: {pedido.cliente} | Novo status: {pedido.status}"
        )
        self.__historico.append(registro)
        return f"[LOG] {registro}"
