from database.connection import get_db_connection


def install():
    connection = get_db_connection()

    try:
        connection.execute("DROP TABLE IF EXISTS aluno")
        connection.execute("DROP TABLE IF EXISTS professores")

        connection.execute("""
            CREATE TABLE aluno (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                idade INTEGER NOT NULL,
                ativo INTEGER NOT NULL DEFAULT 0,
                casaMagica TEXT NOT NULL
            )
        """)

        connection.execute("""
            CREATE TABLE professores (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                experiencia INTEGER NOT NULL,
                ativo INTEGER NOT NULL,
                especialidade TEXT NOT NULL
            )
        """)

        connection.execute(
            "INSERT INTO aluno (nome, idade, ativo, casaMagica) VALUES (?, ?, ?, ?)",
            ("Mateus", 21, 1, "Corvinal"),
        )
        connection.execute(
            "INSERT INTO aluno (nome, idade, ativo, casaMagica) VALUES (?, ?, ?, ?)",
            ("Vinícius", 19, 0, "Corvinal"),
        )
        connection.execute(
            "INSERT INTO aluno (nome, idade, ativo, casaMagica) VALUES (?, ?, ?, ?)",
            ("Carlos", 28, 0, "Grifinória"),
        )
        connection.execute(
            "INSERT INTO aluno (nome, idade, ativo, casaMagica) VALUES (?, ?, ?, ?)",
            ("Paulo", 20, 1, "Sonserina"),
        )
        connection.execute(
            "INSERT INTO aluno (nome, idade, ativo, casaMagica) VALUES (?, ?, ?, ?)",
            ("Daniel", 21, 1, "Sonserina"),
        )

        connection.execute(
            "INSERT INTO professores (nome, experiencia, ativo, especialidade) VALUES (?, ?, ?, ?)",
            ("Carlos Azevedo", 1, 0, "Magia de fogo"),
        )
        connection.execute(
            "INSERT INTO professores (nome, experiencia, ativo, especialidade) VALUES (?, ?, ?, ?)",
            ("João Silva", 5, 1, "Magia de fogo"),
        )
        connection.execute(
            "INSERT INTO professores (nome, experiencia, ativo, especialidade) VALUES (?, ?, ?, ?)",
            ("José Araújo", 10, 1, "Magia Sombria"),
        )
        connection.execute(
            "INSERT INTO professores (nome, experiencia, ativo, especialidade) VALUES (?, ?, ?, ?)",
            ("Lucas Souza", 6, 0, "Magia de defesa"),
        )
        connection.execute(
            "INSERT INTO professores (nome, experiencia, ativo, especialidade) VALUES (?, ?, ?, ?)",
            ("Hugo Almeida", 7, 1, "Magia de defesa"),
        )

        connection.commit()

    finally:
        connection.close()


if __name__ == "__main__":
    install()
    print("Banco de dados instalado com sucesso.")