from abc import ABC, abstractmethod


class Observador(ABC):
    @abstractmethod
    def atualizar(self, pedido) -> str:
        pass
