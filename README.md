# Sistema de Pedidos

Projeto acadêmico desenvolvido em Python utilizando Programação Orientada a Objetos (POO) e o padrão de projeto Observer.

## Canais de notificação
- E-mail
- SMS
- Log de Auditoria

## Como funciona
O programa solicita os dados do cliente e dos produtos, permite escolher os canais de notificação e, sempre que o usuário altera o status do pedido, todos os canais inscritos são avisados automaticamente. Também é possível listar a qualquer momento todas as notificações que já foram enviadas.

## Conceitos de POO
- **Encapsulamento:** atributos privados com validações e acesso controlado via `@property`.
- **Abstração:** `Observador` define o contrato comum `atualizar(pedido)`.
- **Herança:** as classes de notificação herdam de `Observador`.
- **Polimorfismo:** cada canal implementa `atualizar()` de forma diferente.
- **Composição e Agregação:** `Pedido` é composto por `Item` e agrega múltiplos `Observador`.
- **Observer:** `Pedido` notifica automaticamente os observadores inscritos sempre que seu status muda e registra o histórico de notificações enviadas.

## Como executar
1. Instale o Python 3.
2. Abra um terminal na pasta do projeto.
3. Execute `python main.py` (ou `py main.py` no Windows).

## Observação
Esta é uma simulação acadêmica. Não envia e-mails ou mensagens SMS reais.
