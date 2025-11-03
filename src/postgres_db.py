import psycopg2

from src.base_db import BaseDB


class PostgresDB(BaseDB):
    """
    Класс для работы с СУБД PostgreSQL
    создание базы и наполнение
    """

    employers_id_set: set = set()
    vacancies_id_set: set = set()

    def __init__(
        self, dbname: str, dbname_start: str, user: str, password: str, host: str = "localhost", port: str = "5432"
    ) -> None:
        """
        Инициализация класса PostgresDB:
        :param dbname: строка - Имя базы данных
        :param dbname_start: строка - Имя базы данных для первоначального подключения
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
            temp_cursor.execute("SELECT COUNT(*) = 0 FROM pg_catalog.pg_database WHERE datname = %s;", (dbname,))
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

    def _create_tables(self) -> None:
        """
        Метод для создания таблиц работодателей и вакансий
        """
        with self.conn:
            self.cur.execute(
                """
                CREATE TABLE IF NOT EXISTS employers (
                    id_employer SERIAL PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    description TEXT,
                    industries VARCHAR(255),
                    vacancies_url VARCHAR(255) NOT NULL
                );
            """
            )
            self.cur.execute(
                """
                CREATE TABLE IF NOT EXISTS vacancies (
                    vacancy_id SERIAL PRIMARY KEY,
                    id_employer INT REFERENCES employers(id_employer),
                    name VARCHAR(255) NOT NULL,
                    url VARCHAR(255) NOT NULL,
                    description TEXT,
                    salary_from NUMERIC DEFAULT 0,
                    salary_to NUMERIC DEFAULT 0
                );
            """
            )

    def insert_data_employers(self, data: dict) -> None:
        """
        Метод для заполнения таблицы работодателей (employers)
        :param data: словарь с данными по работодателю
        :return: None
        """
        with self.conn:
            # Удаляем вакансии и записи работодателя перед вставкой новых данных
            self.cur.execute(
                """
                DELETE FROM vacancies WHERE id_employer=%s;
                DELETE FROM employers WHERE id_employer=%s;
                """,
                (data["id"], data["id"]),
            )

            # Вставляем работодателя
            id_employer = data.get("id", "0")
            name = data.get("name", "No Name")
            description = data.get("description", "")
            industries = data.get("industries", "")
            if len(industries) == 0:
                industries = ""
            else:
                industries = industries[0].get("name", "")
            vacancies_url = data.get("vacancies_url", f"https://api.hh.ru/vacancies?employer_id={id_employer}")
            self.employers_id_set.add(id_employer)
            self.cur.execute(
                """
                INSERT INTO employers (id_employer, name, description, industries, vacancies_url)
                VALUES (%s, %s, %s, %s, %s);
                """,
                (id_employer, name, description, industries, vacancies_url),
            )

    def insert_data_vacancies(self, data: list[dict]) -> None:
        """
        Метод для заполнения таблицы вакансий (vacancies)
        :param data: словарь с данными по вакансиям
        :return: None
        """
        with self.conn:
            for vacancy in data:

                # Удаляем вакансию перед вставкой новых данных
                self.cur.execute(
                    """
                    DELETE FROM vacancies WHERE vacancy_id=%s;
                    """,
                    (vacancy["id"],),
                )

                # Вставляем вакансию
                vacancy_id = vacancy.get("id", "0")
                id_employer = vacancy.get("employer", "0").get("id", "0")
                name = vacancy.get("name", "No Name")
                url = vacancy.get("alternate_url", "https://hh.ru/vacancy")
                description = vacancy.get("snippet", "").get("requirement", "")
                salary = vacancy.get("salary") or {}
                salary_from = salary.get("from", 0) or 0  # Присваиваем 0, если значение None
                salary_to = salary.get("to", 0) or 0  # Аналогично

                # Обработка границ зарплаты
                if salary_from == 0 and salary_to > 0:
                    salary_from = salary_to // 2
                elif salary_to == 0 and salary_from > 0:
                    salary_to = salary_from
                elif salary_from > salary_to and salary_from > 0 and salary_to > 0:
                    salary_from, salary_to = salary_to, salary_from

                self.vacancies_id_set.add(vacancy_id)
                self.cur.execute(
                    """
                    INSERT INTO vacancies (vacancy_id, id_employer, name, url, description, salary_from, salary_to)
                    VALUES (%s, %s, %s, %s, %s, %s, %s);
                    """,
                    (vacancy_id, id_employer, name, url, description, salary_from, salary_to),
                )
