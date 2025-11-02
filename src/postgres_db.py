import psycopg2

from src.base_db import BaseDB


class PostgresDB(BaseDB):
    """
    Класс для работы с СУБД PostgreSQL
    """
    def __init__(
            self, 
            dbname: str, 
            dbname_start: str,
            user: str, 
            password: str, 
            host: str = 'localhost', 
            port: str = '5432'
        ) -> None:
        """
        Инициализация класса PostgresDB:
        :param dbname: строка - Имя базы данных
        :param user: строка - Имя пользователя базы данных
        :param password: строка - Пароль базы данных
        :param host: строка - Хост для базы данных
        :param port: строка - Порт для базы данных
        :return: None
        """        
        try:
            temp_conn = psycopg2.connect(dbname=dbname_start, user=user, password=password, host=host, port=port)
            temp_conn.autocommit = True  # Включаем автокоммит, чтобы CREATE DATABASE работал вне транзакции
            temp_cursor = temp_conn.cursor()
            temp_cursor.execute(f"SELECT COUNT(*) = 0 FROM pg_catalog.pg_database WHERE datname = %s;", (dbname,))
            not_exists = temp_cursor.fetchone()[0]

            if not_exists:
                temp_cursor.execute(f"CREATE DATABASE {dbname};")

            temp_cursor.close()
            temp_conn.close()

            # Подключаемся к целевой базе данных
            self.conn = psycopg2.connect(dbname=dbname, user=user, password=password, host=host, port=port)
            self.cur = self.conn.cursor()
            self._create_tables()

        except Exception as e:
            raise RuntimeError(f"Произошла ошибка при создании базы данных: {e}")


    def _create_tables(self):
        """
        Метод для создания таблиц работодателей и вакансий
        """
        with self.conn:
            self.cur.execute("""
                CREATE TABLE IF NOT EXISTS employers (
                    id_employer SERIAL PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    description TEXT,
                    industries VARCHAR(255),
                    vacancies_url VARCHAR(255) NOT NULL
                );
            """)
            self.cur.execute("""
                CREATE TABLE IF NOT EXISTS vacancies (
                    vacancy_id SERIAL PRIMARY KEY,
                    id_employer INT REFERENCES employers(id_employer),
                    name VARCHAR(255) NOT NULL,
                    url VARCHAR(255) NOT NULL,
                    description TEXT,
                    salary_from NUMERIC DEFAULT 0,
                    salary_to NUMERIC DEFAULT 0
                );
            """)
