from decimal import Decimal


class Item:
    def __init__(self, nome: str, preco: Decimal, quantidade: int = 1):
        if not nome or not nome.strip():
            raise ValueError("O nome do item não pode ser vazio.")
        if preco <= 0:
            raise ValueError("O preço deve ser maior que zero.")
        if quantidade <= 0:
            raise ValueError("A quantidade deve ser maior que zero.")

        self.__nome = nome.strip()
        self.__preco = Decimal(preco)
        self.__quantidade = int(quantidade)

    @property
    def nome(self) -> str:
        return self.__nome

    @property
    def preco(self) -> Decimal:
        return self.__preco

    @property
    def quantidade(self) -> int:
        return self.__quantidade

    def calcular_subtotal(self) -> Decimal:
        return self.__preco * self.__quantidade
