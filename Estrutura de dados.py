class NoPaciente:
    def __init__(self, cpf, nome, prioridade, ordem_chegada):
        self.cpf = cpf
        self.nome = nome
        self.prioridade = prioridade  # 1 (mais urgente) a 5 (menos urgente)
        self.ordem_chegada = ordem_chegada  # desempate fifo
        self.proximo = None

    def __str__(self):
        return f"[Prioridade: {self.prioridade}] CPF: {self.cpf} | Nome: {self.nome} | Chegada: #{self.ordem_chegada}"


class ListaEncadeadaPrioridade:
    def __init__(self):
        self.head = None
        self._contador_chegada = 0

    def esta_vazia(self):
        return self.head is None

    def inserir_paciente(self, cpf, nome, prioridade):
        self._contador_chegada += 1
        novo_no = NoPaciente(cpf, nome, prioridade, self._contador_chegada)

        # caso 1: Lista vazia ou o novo paciente tem mais urgência que o primeiro (cabeça)
        # critério: menor prioridade numérica ou, em caso de empate, menor ordem de chegada
        if self.esta_vazia() or (
            novo_no.prioridade < self.head.prioridade
            or (
                novo_no.prioridade == self.head.prioridade
                and novo_no.ordem_chegada < self.head.ordem_chegada
            )
        ):
            novo_no.proximo = self.head
            self.head = novo_no
            print(f"Paciente {nome} inserido com sucesso!")
            return

        # caso 2: inserir no meio ou fim
        atual = self.head
        while atual.proximo is not None:
            # verifica se o novo paciente deve entrar antes do próximo nó
            if (
                novo_no.prioridade < atual.proximo.prioridade
                or (
                    novo_no.prioridade == atual.proximo.prioridade
                    and novo_no.ordem_chegada < atual.proximo.ordem_chegada
                )
            ):
                break
            atual = atual.proximo

        novo_no.proximo = atual.proximo
        atual.proximo = novo_no
        print(f"Paciente {nome} inserido com sucesso!")

    def chamar_proximo(self):
        if self.esta_vazia():
            return None
        
        paciente_atendido = self.head
        self.head = self.head.proximo
        paciente_atendido.proximo = None  # Desconecta da lista
        return paciente_atendido

    def buscar_paciente(self, cpf):
        atual = self.head
        while atual is not None:
            if atual.cpf == cpf:
                return atual
            atual = atual.proximo
        return None

    def listar_pacientes(self):
        pacientes = []
        atual = self.head
        while atual is not None:
            pacientes.append(atual)
            atual = atual.proximo
        return pacientes

    def atualizar_prioridade(self, cpf, nova_prioridade):
        # Busca o paciente na lista
        paciente = self.buscar_paciente(cpf)
        if not paciente:
            print(f"Paciente com CPF {cpf} não encontrado na fila.")
            return False

        nome = paciente.nome
        ordem_chegada = paciente.ordem_chegada

        # Remove o paciente da posição atual
        self._remover_por_cpf(cpf)

        # Reinsere o paciente com a nova prioridade (mantendo o mesmo número de ordem de chegada original)
        self._contador_chegada -= 1  # Ajusta temporariamente para não inflar a ordem
        self.inserir_paciente_com_ordem(cpf, nome, nova_prioridade, ordem_chegada)
        print(f"Prioridade do paciente {nome} atualizada para {nova_prioridade}.")
        return True

    def _remover_por_cpf(self, cpf):
        if self.esta_vazia():
            return

        if self.head.cpf == cpf:
            self.head = self.head.proximo
            return

        atual = self.head
        while atual.proximo is not None:
            if atual.proximo.cpf == cpf:
                atual.proximo = atual.proximo.proximo
                return
            atual = atual.proximo

    def inserir_paciente_com_ordem(self, cpf, nome, prioridade, ordem_chegada):
        # Método auxiliar para reinserir mantendo a ordem de chegada original após mudança de prioridade
        self._contador_chegada += 1
        novo_no = NoPaciente(cpf, nome, prioridade, ordem_chegada)

        if self.esta_vazia() or (
            novo_no.prioridade < self.head.prioridade
            or (
                novo_no.prioridade == self.head.prioridade
                and novo_no.ordem_chegada < self.head.ordem_chegada
            )
        ):
            novo_no.proximo = self.head
            self.head = novo_no
            return

        atual = self.head
        while atual.proximo is not None:
            if (
                novo_no.prioridade < atual.proximo.prioridade
                or (
                    novo_no.prioridade == atual.proximo.prioridade
                    and novo_no.ordem_chegada < atual.proximo.ordem_chegada
                )
            ):
                break
            atual = atual.proximo

        novo_no.proximo = atual.proximo
        atual.proximo = novo_no


#  Menu interativo para testes 
def menu():
    fila = ListaEncadeadaPrioridade()

    while True:
        print("\n--- SISTEMA DE TRIAGEM HOSPITALAR ---")
        print("1. Inserir Paciente")
        print("2. Chamar Próximo Paciente (Atendimento)")
        print("3. Buscar Paciente por CPF")
        print("4. Listar Fila de Espera")
        print("5. Atualizar Prioridade de Paciente")
        print("6. Sair")
        
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "1":
            cpf = input("Digite o CPF do paciente: ").strip()
            nome = input("Digite o nome do paciente: ").strip()
            try:
                prioridade = int(input("Digite a prioridade (1 a 5, sendo 1 mais urgente): "))
                if 1 <= prioridade <= 5:
                    fila.inserir_paciente(cpf, nome, prioridade)
                else:
                    print("Erro: A prioridade deve ser um número entre 1 e 5.")
            except ValueError:
                print("Erro: Digite um número válido para a prioridade.")

        elif opcao == "2":
            atendido = fila.chamar_proximo()
            if atendido:
                print(f"\n[CHAMANDO PARA ATENDIMENTO] -> {atendido}")
            else:
                print("A fila está vazia!")

        elif opcao == "3":
            cpf = input("Digite o CPF que deseja buscar: ").strip()
            paciente = fila.buscar_paciente(cpf)
            if paciente:
                print(f"\n[ENCONTRADO] {paciente}")
            else:
                print("Paciente não encontrado na fila.")

        elif opcao == "4":
            lista = fila.listar_pacientes()
            if not lista:
                print("\nA fila está vazia.")
            else:
                print(f"\n--- FILA DE ESPERA ({len(lista)} pacientes) ---")
                for p in lista:
                    print(p)

        elif opcao == "5":
            cpf = input("Digite o CPF do paciente cuja prioridade mudou: ").strip()
            try:
                nova_prioridade = int(input("Digite a nova prioridade (1 a 5): "))
                if 1 <= nova_prioridade <= 5:
                    fila.atualizar_prioridade(cpf, nova_prioridade)
                else:
                    print("Erro: A prioridade deve ser entre 1 e 5.")
            except ValueError:
                print("Erro: Digite um número válido.")

        elif opcao == "6":
            print("Saindo do sistema. Até logo!")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()