class Cliente:
        def __init__(self, nome, cpf):
                self.__nome = nome
                        self.__cpf = cpf

                            @property
                                def nome(self):
                                        return self.__nome

                                            @property
                                                def cpf(self):
                                                        return self.__cpf

                                                            def exibir_dados(self):
                                                                    print(f"Nome: {self.__nome}")
                                                                            print(f"CPF: {self.__cpf}")