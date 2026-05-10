from contas.conta import Conta


class ContaCorrente(Conta):
    def __init__(self, numero, cliente, limite=1000):
            super().__init__(numero, cliente)
                    self.__limite = limite

                        @property
                            def limite(self):
                                    return self.__limite

                                        def sacar(self, valor):
                                                if valor > self.saldo + self.__limite:
                                                            print("Limite insuficiente!")
                                                                        return

                                                                                if valor <= 0:
                                                                                            print("Valor inválido!")
                                                                                                        return

                                                                                                                novo_saldo = self.saldo - valor

                                                                                                                        self._Conta__saldo = novo_saldo

                                                                                                                                self.historico.adicionar_operacao(
                                                                                                                                            f"Saque Conta Corrente: R$ {valor:.2f}"
                                                                                                                                                    )

                                                                                                                                                            print("Saque realizado na conta corrente!")