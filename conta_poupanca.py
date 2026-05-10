from contas.conta import Conta


class ContaPoupanca(Conta):
    def __init__(self, numero, cliente):
            super().__init__(numero, cliente)

                def sacar(self, valor):
                        if valor > self.saldo:
                                    print("Saldo insuficiente na poupança!")
                                                return

                                                        if valor <= 0:
                                                                    print("Valor inválido!")
                                                                                return

                                                                                        self._Conta__saldo -= valor

                                                                                                self.historico.adicionar_operacao(
                                                                                                            f"Saque Conta Poupança: R$ {valor:.2f}"
                                                                                                                    )

                                                                                                                            print("Saque realizado na conta poupança!")