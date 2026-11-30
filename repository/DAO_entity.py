from database.connection import get_db_connection
from entities.entity import Aluno


class DAOEntity:

    def create(self, aluno):
        connection = get_db_connection()
        try:
            cursor = connection.execute(
                "INSERT INTO aluno (nome, idade, ativo, casaMagica) VALUES (?, ?, ?, ?)",
                (aluno.nome, aluno.idade, int(aluno.ativo), aluno.casaMagica),
            )
            connection.commit()
            aluno.id = cursor.lastrowid
            return aluno
        finally:
            connection.close()

    def find_all(self):
        connection = get_db_connection()
        try:
            cursor = connection.execute(
                "SELECT id, nome, idade, ativo, casaMagica FROM aluno"
            )
            rows = cursor.fetchall()
            return [
                Aluno(
                    nome=row[1],
                    idade=row[2],
                    ativo=bool(row[3]),
                    casaMagica=row[4],
                    id=row[0],
                )
                for row in rows
            ]
        finally:
            connection.close()

    def find_by_id(self, aluno_id):
        connection = get_db_connection()
        try:
            cursor = connection.execute(
                "SELECT id, nome, idade, ativo, casaMagica FROM aluno WHERE id = ?",
                (aluno_id,),
            )
            row = cursor.fetchone()
            if row is None:
                return None
            return Aluno(
                nome=row[1],
                idade=row[2],
                ativo=bool(row[3]),
                casaMagica=row[4],
                id=row[0],
            )
        finally:
            connection.close()

    def update(self, aluno):
        connection = get_db_connection()
        try:
            cursor = connection.execute(
                "UPDATE aluno SET nome = ?, idade = ?, ativo = ?, casaMagica = ? WHERE id = ?",
                (
                    aluno.nome,
                    aluno.idade,
                    int(aluno.ativo),
                    aluno.casaMagica,
                    aluno.id,
                ),
            )
            connection.commit()
            return cursor.rowcount > 0
        finally:
            connection.close()

    def delete(self, aluno_id):
        connection = get_db_connection()
        try:
            cursor = connection.execute(
                "DELETE FROM aluno WHERE id = ?",
                (aluno_id,),
            )
            connection.commit()
            return cursor.rowcount > 0
        finally:
            connection.close()
            
    def delete(self, aluno_id):
        connection = get_db_connection()
        try:
            cursor = connection.execute(
                "DELETE FROM aluno WHERE id = ?",
                (aluno_id,),
            )
            connection.commit()
            return cursor.rowcount > 0
        finally:
            connection.close()

    def find_distinct_tipos(self):
        connection = get_db_connection()
        try:
            cursor = connection.execute("SELECT DISTINCT casaMagica FROM aluno")
            return [row[0] for row in cursor.fetchall()]
        finally:
            connection.close()

    def count_by_tipo(self, casa_magica):
        connection = get_db_connection()
        try:
            cursor = connection.execute(
                "SELECT COUNT(*) FROM aluno WHERE casaMagica = ?",
                (casa_magica,),
            )
            return cursor.fetchone()[0]
        finally:
            connection.close()

    def delete_by_tipo(self, casa_magica):
        connection = get_db_connection()
        try:
            cursor = connection.execute(
                "DELETE FROM aluno WHERE casaMagica = ?",
                (casa_magica,),
            )
            connection.commit()
            return cursor.rowcount
        finally:
            connection.close()

    def count_by_ativo(self, ativo):
        connection = get_db_connection()
        try:
            cursor = connection.execute(
                "SELECT COUNT(*) FROM aluno WHERE ativo = ?",
                (int(ativo),),
            )
            return cursor.fetchone()[0]
        finally:
            connection.close()

    def delete_by_ativo(self, ativo):
        connection = get_db_connection()
        try:
            cursor = connection.execute(
                "DELETE FROM aluno WHERE ativo = ?",
                (int(ativo),),
            )
            connection.commit()
            return cursor.rowcount
        finally:
            connection.close()

    def count_by_idade(self, operador, idade):
        if operador not in (">", "<"):
            raise ValueError("Operador inválido.")
        connection = get_db_connection()
        try:
            cursor = connection.execute(
                f"SELECT COUNT(*) FROM aluno WHERE idade {operador} ?",
                (idade,),
            )
            return cursor.fetchone()[0]
        finally:
            connection.close()

    def delete_by_idade(self, operador, idade):
        if operador not in (">", "<"):
            raise ValueError("Operador inválido.")
        connection = get_db_connection()
        try:
            cursor = connection.execute(
                f"DELETE FROM aluno WHERE idade {operador} ?",
                (idade,),
            )
            connection.commit()
            return cursor.rowcount
        finally:
            connection.close()