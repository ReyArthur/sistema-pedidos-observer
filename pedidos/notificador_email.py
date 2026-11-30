from pedidos.observador import Observador


class NotificadorEmail(Observador):
    def __init__(self, email: str):
        if not email or not email.strip():
            raise ValueError("O e-mail não pode ser vazio.")
        self.__email = email.strip()

    @property
    def email(self) -> str:
        return self.__email

    def atualizar(self, pedido) -> str:
        return (
            f"[E-MAIL -> {self.__email}] "
            f"Olá, {pedido.cliente}! Seu pedido #{pedido.codigo} "
            f"(R$ {pedido.calcular_total():.2f}) mudou para: {pedido.status}."
        )
