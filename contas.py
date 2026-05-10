from operacoes.historico import Historico


class Conta:
    def __init__(self, numero, cliente):
            self.__numero = numero
                    self.__cliente = cliente
                            self.__saldo = 0
                                    self.__historico = Historico()

                                        @property
                                            def numero(self):
                                                    return self.__numero

                                                        @property
                                                            def cliente(self):
                                                                    return self.__cliente

                                                                        @property
                                                                            def saldo(self):
                                                                                    return self.__saldo

                                                                                        @property
                                                                                            def historico(self):
                                                                                                    return self.__historico

                                                                                                        def depositar(self, valor):
                                                                                                                if valor > 0:
                                                                                                                            self.__saldo += valor
                                                                                                                                        self.__historico.adicionar_operacao(
                                                                                                                                                        f"Depósito de R$ {valor:.2f}"
                                                                                                                                                                    )
                                                                                                                                                                                print("Depósito realizado com sucesso!")
                                                                                                                                                                                        else:
                                                                                                                                                                                                    print("Valor inválido!")

                                                                                                                                                                                                        def sacar(self, valor):
                                                                                                                                                                                                                if valor <= 0:
                                                                                                                                                                                                                            print("Valor inválido!")
                                                                                                                                                                                                                                        return

                                                                                                                                                                                                                                                if valor > self.__saldo:
                                                                                                                                                                                                                                                            print("Saldo insuficiente!")
                                                                                                                                                                                                                                                                        return

                                                                                                                                                                                                                                                                                self.__saldo -= valor
                                                                                                                                                                                                                                                                                        self.__historico.adicionar_operacao(
                                                                                                                                                                                                                                                                                                    f"Saque de R$ {valor:.2f}"
                                                                                                                                                                                                                                                                                                            )
                                                                                                                                                                                                                                                                                                                    print("Saque realizado com sucesso!")

                                                                                                                                                                                                                                                                                                                        def consultar_saldo(self):
                                                                                                                                                                                                                                                                                                                                print(f"Saldo atual: R$ {self.__saldo:.2f}")