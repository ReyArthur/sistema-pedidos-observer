from decimal import Decimal
from pedidos.item import Item
from pedidos.observador import Observador


class Pedido:
    STATUS_VALIDOS = ("CRIADO", "PAGO", "ENVIADO", "ENTREGUE", "CANCELADO")

    def __init__(self, codigo: int, cliente: str):
        if not cliente or not cliente.strip():
            raise ValueError("O nome do cliente não pode ser vazio.")

        self.__codigo = codigo
        self.__cliente = cliente.strip()
        self.__status = "CRIADO"
        self.__itens: list[Item] = []
        self.__observadores: list[Observador] = []
        self.__notificacoes_enviadas: list[str] = []

    @property
    def codigo(self) -> int:
        return self.__codigo

    @property
    def cliente(self) -> str:
        return self.__cliente

    @property
    def status(self) -> str:
        return self.__status

    @property
    def itens(self) -> list[Item]:
        return list(self.__itens)

    @property
    def notificacoes_enviadas(self) -> list[str]:
        return list(self.__notificacoes_enviadas)

    def adicionar_item(self, item: Item) -> None:
        if not isinstance(item, Item):
            raise TypeError("O objeto precisa ser uma instância de Item.")
        self.__itens.append(item)

    def calcular_total(self) -> Decimal:
        return sum((item.calcular_subtotal() for item in self.__itens), Decimal("0.00"))

    def adicionar_observador(self, observador: Observador) -> None:
        if not isinstance(observador, Observador):
            raise TypeError("O observador deve herdar de Observador.")
        if observador not in self.__observadores:
            self.__observadores.append(observador)

    def remover_observador(self, observador: Observador) -> None:
        if observador in self.__observadores:
            self.__observadores.remove(observador)

    def notificar_observadores(self) -> list[str]:
        mensagens = [observador.atualizar(self) for observador in self.__observadores]
        self.__notificacoes_enviadas.extend(mensagens)
        return mensagens

    def listar_notificacoes(self) -> list[str]:
        return list(self.__notificacoes_enviadas)

    def atualizar_status(self, novo_status: str) -> list[str]:
        status_formatado = novo_status.strip().upper()
        if status_formatado not in self.STATUS_VALIDOS:
            raise ValueError(f"Status inválido: {novo_status}")

        if status_formatado == self.__status:
            return [f"O pedido #{self.__codigo} já está com status {self.__status}."]

        self.__status = status_formatado
        return self.notificar_observadores()
