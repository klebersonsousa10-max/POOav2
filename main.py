from clientes.cliente import Cliente
from contas.conta_corrente import ContaCorrente
from contas.conta_poupanca import ContaPoupanca
from sistema.banco import Banco


banco = Banco()


while True:
    print("\n===== SISTEMA BANCÁRIO =====")
        print("1 - Criar Conta")
            print("2 - Depositar")
                print("3 - Sacar")
                    print("4 - Consultar Saldo")
                        print("5 - Histórico")
                            print("6 - Listar Contas")
                                print("0 - Sair")

                                    opcao = input("Escolha uma opção: ")

                                        if opcao == "1":
                                                nome = input("Nome do cliente: ")
                                                        cpf = input("CPF: ")
                                                                numero = input("Número da conta: ")

                                                                        print("1 - Conta Corrente")
                                                                                print("2 - Conta Poupança")

                                                                                        tipo = input("Tipo da conta: ")

                                                                                                cliente = Cliente(nome, cpf)

                                                                                                        if tipo == "1":
                                                                                                                    conta = ContaCorrente(numero, cliente)
                                                                                                                            elif tipo == "2":
                                                                                                                                        conta = ContaPoupanca(numero, cliente)
                                                                                                                                                else:
                                                                                                                                                            print("Tipo inválido!")
                                                                                                                                                                        continue

                                                                                                                                                                                banco.adicionar_conta(conta)

                                                                                                                                                                                        print("Conta criada com sucesso!")

                                                                                                                                                                                            elif opcao == "2":
                                                                                                                                                                                                    numero = input("Número da conta: ")

                                                                                                                                                                                                            conta = banco.buscar_conta(numero)

                                                                                                                                                                                                                    if conta:
                                                                                                                                                                                                                                valor = float(input("Valor do depósito: "))
                                                                                                                                                                                                                                            conta.depositar(valor)
                                                                                                                                                                                                                                                    else:
                                                                                                                                                                                                                                                                print("Conta não encontrada!")

                                                                                                                                                                                                                                                                    elif opcao == "3":
                                                                                                                                                                                                                                                                            numero = input("Número da conta: ")

                                                                                                                                                                                                                                                                                    conta = banco.buscar_conta(numero)

                                                                                                                                                                                                                                                                                            if conta:
                                                                                                                                                                                                                                                                                                        valor = float(input("Valor do saque: "))
                                                                                                                                                                                                                                                                                                                    conta.sacar(valor)
                                                                                                                                                                                                                                                                                                                            else:
                                                                                                                                                                                                                                                                                                                                        print("Conta não encontrada!")

                                                                                                                                                                                                                                                                                                                                            elif opcao == "4":
                                                                                                                                                                                                                                                                                                                                                    numero = input("Número da conta: ")

                                                                                                                                                                                                                                                                                                                                                            conta = banco.buscar_conta(numero)

                                                                                                                                                                                                                                                                                                                                                                    if conta:
                                                                                                                                                                                                                                                                                                                                                                                conta.consultar_saldo()
                                                                                                                                                                                                                                                                                                                                                                                        else:
                                                                                                                                                                                                                                                                                                                                                                                                    print("Conta não encontrada!")

                                                                                                                                                                                                                                                                                                                                                                                                        elif opcao == "5":
                                                                                                                                                                                                                                                                                                                                                                                                                numero = input("Número da conta: ")

                                                                                                                                                                                                                                                                                                                                                                                                                        conta = banco.buscar_conta(numero)

                                                                                                                                                                                                                                                                                                                                                                                                                                if conta:
                                                                                                                                                                                                                                                                                                                                                                                                                                            conta.historico.mostrar_historico()
                                                                                                                                                                                                                                                                                                                                                                                                                                                    else:
                                                                                                                                                                                                                                                                                                                                                                                                                                                                print("Conta não encontrada!")

                                                                                                                                                                                                                                                                                                                                                                                                                                                                    elif opcao == "6":
                                                                                                                                                                                                                                                                                                                                                                                                                                                                            banco.listar_contas()

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                elif opcao == "0":
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        print("Encerrando sistema...")
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                break

                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    else:
                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            print("Opção inválida!")