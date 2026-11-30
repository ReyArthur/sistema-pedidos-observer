from pedidos.observador import Observador


class NotificadorSMS(Observador):
    def __init__(self, telefone: str):
        if not telefone or not telefone.strip():
            raise ValueError("O telefone não pode ser vazio.")
        self.__telefone = telefone.strip()

    @property
    def telefone(self) -> str:
        return self.__telefone

    def atualizar(self, pedido) -> str:
        return (
            f"[SMS -> {self.__telefone}] "
            f"Pedido #{pedido.codigo} atualizado para {pedido.status}."
        )
