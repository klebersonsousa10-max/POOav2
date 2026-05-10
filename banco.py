class Banco:
        def __init__(self):
                self.__contas = []

                    def adicionar_conta(self, conta):
                            self.__contas.append(conta)

                                def listar_contas(self):
                                        if not self.__contas:
                                                    print("Nenhuma conta cadastrada.")
                                                                return

                                                                        print("\n===== CONTAS CADASTRADAS =====")

                                                                                for conta in self.__contas:
                                                                                            print(
                                                                                                            f"Conta: {conta.numero} | "
                                                                                                                            f"Cliente: {conta.cliente.nome} | "
                                                                                                                                            f"Saldo: R$ {conta.saldo:.2f}"
                                                                                                                                                        )

                                                                                                                                                            def buscar_conta(self, numero):
                                                                                                                                                                    for conta in self.__contas:
                                                                                                                                                                                if conta.numero == numero:
                                                                                                                                                                                                return conta

                                                                                                                                                                                                        return None