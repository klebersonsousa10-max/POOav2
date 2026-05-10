class Historico:
        def __init__(self):
                self.__operacoes = []

                    def adicionar_operacao(self, descricao):
                            self.__operacoes.append(descricao)

                                def mostrar_historico(self):
                                        if not self.__operacoes:
                                                    print("Nenhuma operação realizada.")
                                                                return

                                                                        print("\n===== HISTÓRICO =====")

                                                                                for operacao in self.__operacoes:
                                                                                            print(operacao)