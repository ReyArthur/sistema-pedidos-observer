from decimal import Decimal, InvalidOperation

from pedidos.item import Item
from pedidos.pedido import Pedido
from pedidos.notificador_email import NotificadorEmail
from pedidos.notificador_sms import NotificadorSMS
from pedidos.notificador_log import NotificadorLog


def exibir_notificacoes_enviadas(pedido: Pedido) -> None:
    historico = pedido.listar_notificacoes()
    print("\n===== NOTIFICAÇÕES JÁ ENVIADAS =====")
    if not historico:
        print("Nenhuma notificação foi enviada ainda.")
        return

    for indice, mensagem in enumerate(historico, start=1):
        print(f"{indice}. {mensagem}")
    print(f"Total de notificações enviadas: {len(historico)}")


def main():
    print("===== SISTEMA DE PEDIDOS =====")

    try:
        cliente = input("Nome do cliente: ")
        pedido = Pedido(codigo=101, cliente=cliente)

        while True:
            nome_item = input("\nNome do produto: ")
            preco = Decimal(input("Preço do produto: R$ ").replace(",", "."))
            quantidade = int(input("Quantidade: "))
            pedido.adicionar_item(Item(nome_item, preco, quantidade))

            continuar = input("Adicionar outro produto? (s/n): ").strip().lower()
            if continuar != "s":
                break

        print("\nEscolha os canais de notificação:")
        print("1 - Apenas E-mail")
        print("2 - Apenas SMS")
        print("3 - Apenas Log")
        print("4 - Todos os canais (E-mail, SMS e Log)")
        opcao_canal = input("\nDigite sua opção: ").strip()

        if opcao_canal in ("1", "4"):
            email = input("E-mail do cliente: ")
            pedido.adicionar_observador(NotificadorEmail(email))

        if opcao_canal in ("2", "4"):
            telefone = input("Telefone do cliente: ")
            pedido.adicionar_observador(NotificadorSMS(telefone))

        if opcao_canal in ("3", "4"):
            pedido.adicionar_observador(NotificadorLog())

        if opcao_canal not in ("1", "2", "3", "4"):
            print("Opção inválida!")
            return

        status_opcoes = {
            "1": "PAGO",
            "2": "ENVIADO",
            "3": "ENTREGUE",
            "4": "CANCELADO",
        }

        while True:
            print(f"\n===== PEDIDO #{pedido.codigo} | {pedido.cliente} =====")
            print(f"Total: R$ {pedido.calcular_total():.2f} | Status atual: {pedido.status}")
            print("\nEscolha uma opção:")
            print("1 - Alterar status para PAGO")
            print("2 - Alterar status para ENVIADO")
            print("3 - Alterar status para ENTREGUE")
            print("4 - Alterar status para CANCELADO")
            print("5 - Listar notificações já enviadas")
            print("0 - Sair")

            opcao = input("\nDigite sua opção: ").strip()

            if opcao == "0":
                break

            if opcao == "5":
                exibir_notificacoes_enviadas(pedido)
                continue

            if opcao not in status_opcoes:
                print("Opção inválida!")
                continue

            mensagens = pedido.atualizar_status(status_opcoes[opcao])
            print("\n===== NOTIFICAÇÕES DISPARADAS =====")
            for msg in mensagens:
                print(msg)

        exibir_notificacoes_enviadas(pedido)

    except (ValueError, InvalidOperation) as erro:
        print(f"\nErro: {erro}")


if __name__ == "__main__":
    main()
