from database.connection import get_db_connection
from entities.professor import Professor


class DAOProfessor:

    def create(self, professor):
        connection = get_db_connection()
        try:
            cursor = connection.execute(
                "INSERT INTO professor (nome, experiencia, especialidade, ativo) VALUES (?, ?, ?, ?)",
                (professor.nome, int(professor.experiencia), professor.especialidade, bool(professor.ativo),
            )
            )
            connection.commit()
            professor.id = cursor.lastrowid
            return professor
        finally:
            connection.close()

    def find_all(self):
        connection = get_db_connection()
        try:
            cursor = connection.execute(
                "SELECT id, nome, experiencia, especialidade, ativo FROM professor"
            )
            rows = cursor.fetchall()
            return [
                Professor(
                    nome=row[1],
                    experiencia=int(row[2]),
                    especialidade=row[3],
                    ativo=bool(row[4]),
                    id=row[0],
                )
                for row in rows
            ]
        finally:
            connection.close()

    def find_by_id(self, professor_id):
        connection = get_db_connection()
        try:
            cursor = connection.execute(
                "SELECT id, nome, experiencia, especialidade, ativo FROM professor WHERE id = ?",
                (professor_id,),
            )
            row = cursor.fetchone()
            if row is None:
                return None
            return Professor(
                nome=row[1],
                experiencia=int(row[2]),
                especialidade=row[3],
                ativo=bool(row[4]),
                id=row[0],
            )
        finally:
            connection.close()

    def update(self, professor):
        connection = get_db_connection()
        try:
            cursor = connection.execute(
                "UPDATE professor SET nome = ?, experiencia = ?, especialidade = ?, ativo = ? WHERE id = ?",
                (
                    professor.nome,
                    int(professor.experiencia),
                    professor.especialidade,
                    professor.ativo,
                    professor.id,
                ),
            )
            connection.commit()
            return cursor.rowcount > 0
        finally:
            connection.close()

    def delete(self, professor_id):
        connection = get_db_connection()
        try:
            cursor = connection.execute(
                "DELETE FROM professor WHERE id = ?",
                (professor_id,),
            )
            connection.commit()
            return cursor.rowcount > 0
        finally:
            connection.close()
