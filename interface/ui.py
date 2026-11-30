from entities.entity import Aluno
from entities.professor import Professor
from repository.DAO_entity import DAOEntity
from repository.DAOprofessor import DAOProfessor
from services.professorService import ProfessorService
from services.alunoService import alunoService


class Ui:

    def __init__(self):
        self.professor_services = ProfessorService(DAOProfessor())
        self.aluno_services = alunoService(DAOEntity())
        self.MENU_OPTIONS = [
            (1, "Professor", self.menu_entity_one),
            (2, "Aluno", self.menu_entity_two),
        ]
        
    def _ler_id_professor(self, prompt="Informe o ID do professor: "):
        valor = input(prompt).strip()
        if not valor.isdigit():
            raise ValueError("Identificador inválido. Informe um número inteiro positivo.")
        return int(valor)

    def _ler_experiencia(self, prompt="Experiencia (inteiro): "):
        valor = input(prompt).strip()
        try:
            numero = int(valor)
        except ValueError:
            raise ValueError("Experiência inválida. Informe um número inteiro.")
        if numero < 0:
            raise ValueError("A Experiência não pode ser negativa.")
        return numero

    def _ler_professor_ativo(self, prompt="Professor ativo? (S/N ou True/False): "):
        valor = input(prompt).strip().lower()
        if valor in ("s", "sim", "true", "1"):
            return True
        if valor in ("n", "nao", "não", "false", "0"):
            return False
        raise ValueError("Valor booleano inválido. Informe S/N ou True/False.")

    def _solicitar_dados_professor(self):
        nome = input("Nome do professor: ")
        experiencia = self._ler_experiencia()
        ativo = self._ler_professor_ativo()
        especialidade = input(f"Especialidade: ")
        return nome, experiencia, ativo, especialidade

    def _cadastrar_professor(self):
        nome, experiencia, ativo, especialidade = self._solicitar_dados_professor()
        professor = self.professor_services.create(nome, experiencia, ativo, especialidade)
        print(f"Professor cadastrado com sucesso! ID atribuído: {professor.id}")

    def _listar_professores(self):
        professores = self.professor_services.list()
        if not professores:
            print("Nenhum registro disponível.")
            return
        print("\n--- LISTA DE PROFESSORES ---")
        for professor in professores:
            print(professor)

    def _consultar_professor_por_id(self):
        professor_id = self._ler_id_professor()
        professor = self.professor_services.get(professor_id)
        status_ativo = "Sim" if professor.ativo else "Não"
        print("\n--- DETALHES DO PROFESSOR ---")
        print(f"ID: {professor.id}")
        print(f"Nome: {professor.nome}")
        print(f"Experiencia: {professor.experiencia}")
        print(f"Ativo: {status_ativo}")
        print(f"Especialidade: {professor.especialidade}")

    def _atualizar_professor(self):
        professor_id = self._ler_id_professor()
        self.professor_services.get(professor_id)
        nome, experiencia, ativo, especialidade = self._solicitar_dados_professor()
        self.professor_services.update(professor_id, nome, experiencia, ativo, especialidade)
        print("Professor atualizado com sucesso!")

    def _excluir_professor(self):
        professor_id = self._ler_id_professor()
        professor = self.professor_services.get(professor_id)
        print(f"Registro selecionado: {professor}")
        confirmacao = input("Confirma a exclusão? (S/N): ").strip().upper()
        if confirmacao == "S":
            self.professor_services.delete(professor_id)
            print("Professor excluído com sucesso!")
        else:
            print("Operação cancelada.")

    def _ler_id(self, prompt="Informe o ID do aluno: "):
        valor = input(prompt).strip()
        if not valor.isdigit():
            raise ValueError("Identificador inválido. Informe um número inteiro positivo.")
        return int(valor)

    def _ler_idade(self, prompt="Idade (inteiro): "):
        valor = input(prompt).strip()
        try:
            numero = int(valor)
        except ValueError:
            raise ValueError("Idade inválida. Informe um número inteiro.")
        if numero < 0:
            raise ValueError("A idade não pode ser negativa.")
        return numero

    def _ler_ativo(self, prompt="Aluno ativo? (S/N ou True/False): "):
        valor = input(prompt).strip().lower()
        if valor in ("s", "sim", "true", "1"):
            return True
        if valor in ("n", "nao", "não", "false", "0"):
            return False
        raise ValueError("Valor booleano inválido. Informe S/N ou True/False.")

    def _confirmar_exclusao(self, mensagem="Confirma a exclusão? (S/N): "):
        resposta = input(mensagem).strip().upper()
        return resposta == "S"

    def _solicitar_dados_aluno(self):
        nome = input("Nome do aluno: ")
        idade = self._ler_idade()
        ativo = self._ler_ativo()
        opcoes = ", ".join(Aluno.CASAS)
        casaMagica = input(f"Casa Mágica ({opcoes}): ")
        return nome, idade, ativo, casaMagica

    def _cadastrar_aluno(self):
        nome, idade, ativo, casaMagica = self._solicitar_dados_aluno()
        aluno = self.aluno_services.create(nome, idade, ativo, casaMagica)
        print(f"Aluno cadastrado com sucesso! ID atribuído: {aluno.id}")

    def _listar_alunos(self):
        alunos = self.aluno_services.list()
        if not alunos:
            print("Nenhum registro disponível.")
            return
        print("\n--- LISTA DE ALUNOS ---")
        for aluno in alunos:
            print(aluno)

    def _consultar_aluno_por_id(self):
        aluno_id = self._ler_id()
        aluno = self.aluno_services.get(aluno_id)
        status_ativo = "Sim" if aluno.ativo else "Não"
        print("\n--- DETALHES DO ALUNO ---")
        print(f"ID: {aluno.id}")
        print(f"Nome: {aluno.nome}")
        print(f"Idade: {aluno.idade}")
        print(f"Ativo: {status_ativo}")
        print(f"Casa Mágica: {aluno.casaMagica}")

    def _atualizar_aluno(self):
        aluno_id = self._ler_id()
        self.aluno_services.get(aluno_id)
        nome, idade, ativo, casaMagica = self._solicitar_dados_aluno()
        self.aluno_services.update(aluno_id, nome, idade, ativo, casaMagica)
        print("Aluno atualizado com sucesso!")

    def _excluir_aluno(self):
        aluno_id = self._ler_id()
        aluno = self.aluno_services.get(aluno_id)
        print(f"Registro selecionado: {aluno}")
        confirmacao = input("Confirma a exclusão? (S/N): ").strip().upper()
        if confirmacao == "S":
        if self._confirmar_exclusao():
            self.aluno_services.delete(aluno_id)
            print("Aluno excluído com sucesso!")
        else:
            print("Operação cancelada.")

    def _excluir_em_lote(self):
        print("\n--- EXCLUSÃO EM LOTE ---")
        print("1 - Por Tipo (Casa Mágica)")
        print("2 - Por Boolean (Ativo)")
        print("3 - Por Integer (Idade)")
        print("0 - Cancelar")

        criterio = input("Escolha o critério de exclusão: ").strip()

        if criterio == "0":
            print("Operação cancelada.")
            return

        elif criterio == "1":
            tipos = self.aluno_services.listar_tipos_existentes()
            if tipos:
                print(f"Tipos cadastrados atualmente: {', '.join(tipos)}")
            casa = input("Informe a Casa Mágica para exclusão: ").strip()
            qtd = self.aluno_services.contar_por_tipo(casa)
            if qtd == 0:
                print("Nenhum registro encontrado para esse critério.")
                return
            print(f"Quantidade de registros que serão excluídos: {qtd}")
            if self._confirmar_exclusao("Confirma a exclusão em lote? (S/N): "):
                removidos = self.aluno_services.excluir_por_tipo(casa)
                print(f"{removidos} registro(s) excluído(s) com sucesso!")
            else:
                print("Operação cancelada.")

        elif criterio == "2":
            print("1 - True (Ativo)")
            print("2 - False (Inativo)")
            escolha = input("Selecione o valor booleano: ").strip()
            if escolha == "1":
                valor_bool = True
            elif escolha == "2":
                valor_bool = False
            else:
                raise ValueError("Opção inválida. Escolha 1 ou 2.")

            qtd = self.aluno_services.contar_por_ativo(valor_bool)
            if qtd == 0:
                print("Nenhum registro encontrado para esse critério.")
                return
            print(f"Quantidade de registros que serão excluídos: {qtd}")
            if self._confirmar_exclusao("Confirma a exclusão em lote? (S/N): "):
                removidos = self.aluno_services.excluir_por_ativo(valor_bool)
                print(f"{removidos} registro(s) excluído(s) com sucesso!")
            else:
                print("Operação cancelada.")

        elif criterio == "3":
            print("1 - Superior a (>)")
            print("2 - Inferior a (<)")
            op_escolha = input("Selecione a condição: ").strip()
            if op_escolha == "1":
                operador = ">"
            elif op_escolha == "2":
                operador = "<"
            else:
                raise ValueError("Opção inválida. Escolha 1 ou 2.")

            idade_ref = self._ler_idade("Informe a idade de referência: ")
            qtd = self.aluno_services.contar_por_idade(operador, idade_ref)
            if qtd == 0:
                print("Nenhum registro encontrado para esse critério.")
                return
            print(f"Quantidade de registros que serão excluídos: {qtd}")
            if self._confirmar_exclusao("Confirma a exclusão em lote? (S/N): "):
                removidos = self.aluno_services.excluir_por_idade(operador, idade_ref)
                print(f"{removidos} registro(s) excluído(s) com sucesso!")
            else:
                print("Operação cancelada.")

        else:
            print("Critério inválido.")

    def show(self):
        while True:
            print("\n===== ESCOLA DE MAGIA =====")

            for number, description, action in self.MENU_OPTIONS:
                print(f"{number} - {description}")

            print("0 - Sair")

            option = input("Escolha uma opção: ").strip()

            if option == "0":
                print("Encerrando...")
                break

            selected = False

            for item in self.MENU_OPTIONS:
                if str(item[0]) == option:
                    item[2]()
                    selected = True
                    break

            if not selected:
                print("Opção inválida. Tente novamente.")

    def menu_entity_one(self):
        while True:
            print("\n===== ESCOLA DE MAGIA =====")
            print("== Professor ==")
            print("1 - Cadastrar Professor")
            print("2 - Listar Professores")
            print("3 - Procurar Professor por ID")
            print("4 - Atualizar Professor por ID")
            print("5 - Excluir Professor por ID")
            print("0 - Voltar")

            option = input("Escolha uma opção: ").strip()

            try:
                if option == "0":
                    print("Voltando ao menu principal...")
                    break
                elif option == "1":
                    self._cadastrar_professor()
                elif option == "2":
                    self._listar_professores()
                elif option == "3":
                    self._consultar_professor_por_id()
                elif option == "4":
                    self._atualizar_professor()
                elif option == "5":
                    self._excluir_professor()
                else:
                    print("Opção inválida. Tente novamente.")
            except ValueError as e:
                print(f"Aviso: {e}")
            if option == "0":
                print("Voltando ao menu principal...")
                break
            else:
                print("Opção Professor.")

    def menu_entity_two(self):
        while True:
            print("\n===== ESCOLA DE MAGIA =====")
            print("== Aluno ==")
            print("1 - Cadastrar Aluno")
            print("2 - Listar Alunos")
            print("3 - Procurar Aluno por ID")
            print("4 - Atualizar Aluno por ID")
            print("5 - Excluir Aluno por ID")
            print("6 - Excluir Alunos em Lote")
            print("0 - Voltar")

            option = input("Escolha uma opção: ").strip()

            try:
                if option == "0":
                    print("Voltando ao menu principal...")
                    break
                elif option == "1":
                    self._cadastrar_aluno()
                elif option == "2":
                    self._listar_alunos()
                elif option == "3":
                    self._consultar_aluno_por_id()
                elif option == "4":
                    self._atualizar_aluno()
                elif option == "5":
                    self._excluir_aluno()
                elif option == "6":
                    self._excluir_em_lote()
                else:
                    print("Opção inválida. Tente novamente.")
            except ValueError as e:
                print(f"Aviso: {e}")
                
