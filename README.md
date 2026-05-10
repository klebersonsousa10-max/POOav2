# POOav2

# Sistema de Caixa Eletrônico (ATM)

Projeto desenvolvido em Python utilizando Programação Orientada a Objetos.

## Funcionalidades

- Criar conta
- Depositar dinheiro
- Sacar dinheiro
- Consultar saldo
- Exibir histórico
- Listar contas

## Conceitos de POO utilizados

### Pacotes
O sistema foi dividido em pacotes:
- contas
- clientes
- operacoes
- sistema

### Classes e Objetos
Classes criadas:
- Conta
- ContaCorrente
- ContaPoupanca
- Cliente
- Historico
- Banco

### Herança
ContaCorrente e ContaPoupanca herdam da classe Conta.

### Polimorfismo
O método sacar() possui comportamento diferente em cada tipo de conta.

### Agregação
A classe Banco agrega várias contas.

### Composição
A classe Conta possui um Histórico.

### Encapsulamento
Atributos privados utilizando __.

## Como executar

Abra o terminal na pasta do projeto e execute:

```bash
python main.py