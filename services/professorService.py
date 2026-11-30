from entities.professor import Professor


class ProfessorService:

    def __init__(self, repository):
        self.repository = repository

    def _validar_dados(self, nome, experiencia, ativo, especialidade):
        if not isinstance(nome, str) or not nome.strip():
            raise ValueError("O nome é obrigatório e não pode conter apenas espaços em branco.")

        if isinstance(experiencia, bool) or not isinstance(experiencia, int) or experiencia < 0:
            raise ValueError("A experiência deve ser um número inteiro maior ou igual a zero.")

        if not isinstance(ativo, bool):
            raise ValueError("O status ativo deve ser um valor booleano.")
        
        if especialidade is null or especialidade is "":
            especialidade = "Não Informado"


    def create(self, nome, experiencia, ativo, especialidade):
        self._validar_dados(nome, experiencia, ativo, especialidade)
        professor = Professor(
            nome=nome.strip(),
            experiencia=experiencia,
            ativo=ativo,
            especialidade=especialidade,
        )
        return self.repository.create(professor)

    def list(self):
        return self.repository.find_all()

    def get(self, professor_id):
        professor = self.repository.find_by_id(professor_id)
        if professor is None:
            raise ValueError("Professor não encontrado.")
        return professor

    def update(self, professor_id, nome, experiencia, ativo, especialidade):
        professor_existe = self.repository.find_by_id(professor_id)
        if professor_existe is None:
            raise ValueError("Professor não encontrado.")

        if not nome or not nome.strip():
            raise ValueError("O nome é obrigatório e não pode ser vazio.")

        professor_existe.nome = nome.strip()
        professor_existe.especialidade = especialidade.strip() if especialidade else "Não Informado"
        self.repository.update(professor_existe)
        return professor_existe

    def delete(self, professor_id):
        professor_existe = self.repository.find_by_id(professor_id)
        if professor_existe is None:
            raise ValueError("Professor não encontrado.")
        return self.repository.delete(professor_id)

    def ativar(self, professor_id):
        professor_existe = self.repository.find_by_id(professor_id)
        if professor_existe is None:
            raise ValueError("Professor não encontrado.")
        self.repository.update_status(professor_id, True)
        professor_existe.ativo = True
        return professor_existe

    def desativar(self, professor_id):
        professor_existe = self.repository.find_by_id(professor_id)
        if professor_existe is None:
            raise ValueError("Professor não encontrado.")
        self.repository.update_status(professor_id, False)
        professor_existe.ativo = False
        return professor_existe