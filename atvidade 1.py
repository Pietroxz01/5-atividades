class GerenciadorTarefas:
    def __init__(self):
        self.tarefas = []
    
    def adicionar_tarefa(self):
        print("\n" + "="*40)
        print(" ADICIONAR NOVA TAREFA")
        print("="*40)
        
        titulo = input("Digite o título da tarefa: ").strip()
        if not titulo:
            print(" O título não pode estar vazio. Tarefa não adicionada.")
            return
        
        descricao = input("Digite a descrição (opcional): ").strip()
        prioridade = input("Prioridade (alta/média/baixa) [média]: ").strip().lower()
        

        if prioridade not in ["alta", "média", "baixa", ""]:
            print("  Prioridade inválida. Usando 'média' como padrão.")
            prioridade = "média"
        elif prioridade == "":
            prioridade = "média"
        
        tarefa = {
            "titulo": titulo,
            "descricao": descricao if descricao else "Sem descrição",
            "prioridade": prioridade,
            "concluida": False
        }
        
        self.tarefas.append(tarefa)
        print(f" Tarefa '{titulo}' adicionada com sucesso!")
    
    def remover_tarefa(self):
        if not self.tarefas:
            print(" Não há tarefas para remover.")
            return
        
        self.listar_tarefas()
        
        try:
            indice = int(input("\nDigite o número da tarefa que deseja remover: ")) - 1
            if 0 <= indice < len(self.tarefas):
                tarefa_removida = self.tarefas.pop(indice)
                print(f"  Tarefa '{tarefa_removida['titulo']}' removida com sucesso!")
            else:
                print(" Número de tarefa inválido.")
        except ValueError:
            print(" Por favor, digite um número válido.")
    
    def listar_tarefas(self):
        print("\n" + "="*60)
        print(" LISTA DE TAREFAS")
        print("="*60)
        
        if not self.tarefas:
            print("🎉 Você não tem tarefas pendentes!")
            return
        
        for i, tarefa in enumerate(self.tarefas, 1):
            status = "feito" if tarefa["concluida"] else "esperando"
            print(f"{i}. {status} {tarefa['titulo']}")
            print(f"   Descrição: {tarefa['descricao']}")
            print(f"   Prioridade: {tarefa['prioridade'].capitalize()}")
            print("-" * 40)
    
    def marcar_concluida(self):
        if not self.tarefas:
            print(" Não há tarefas para marcar como concluídas.")
            return
        
        self.listar_tarefas()
        
        try:
            indice = int(input("\nDigite o número da tarefa concluída: ")) - 1
            if 0 <= indice < len(self.tarefas):
                if not self.tarefas[indice]["concluida"]:
                    self.tarefas[indice]["concluida"] = True
                    print(f" Tarefa '{self.tarefas[indice]['titulo']}' marcada como concluída!")
                else:
                    print("ℹ Esta tarefa já estava concluída.")
            else:
                print(" Número de tarefa inválido.")
        except ValueError:
            print(" Por favor, digite um número válido.")
    
    def exibir_menu(self):
        while True:
            print("\n" + "="*40)
            print(" GERENCIADOR DE TAREFAS")
            print("="*40)
            print("1. Adicionar tarefa")
            print("2. Remover tarefa")
            print("3. Listar tarefas")
            print("4. Marcar tarefa como concluída")
            print("5. Sair")
            print("="*40)
            
            opcao = input("Escolha uma opção (1-5): ").strip()
            
            if opcao == "1":
                self.adicionar_tarefa()
            elif opcao == "2":
                self.remover_tarefa()
            elif opcao == "3":
                self.listar_tarefas()
            elif opcao == "4":
                self.marcar_concluida()
            elif opcao == "5":
                print(" Obrigado por usar o Gerenciador de Tarefas, Até logo!")
                break
            else:
                print(" Opção inválida. Por favor escolha uma opção entre 1 e 5.")

if __name__ == "__main__":
    print("Bem-vindo ao Gerenciador de Tarefas")
    gerenciador = GerenciadorTarefas()
    gerenciador.exibir_menu()