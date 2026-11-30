class Professor:
    def __init__(self, nome, experiencia, especialidade, ativo, id=None):
        self.id = id
        self.nome = nome
        self.experiencia = experiencia
        self.ativo = bool(ativo)
        self.especialidade = especialidade

    def __str__(self):
        situacao = "Ativo" if self.ativo else "Inativo"
        especialidade_vazia = self.especialidade if self.especialidade else "Não Informado"
        return f"ID: {self.id} | Nome: {self.nome} | Experiência: {self.experiencia} | Especialidade: {especialidade_vazia} | Situação: {situacao}"
