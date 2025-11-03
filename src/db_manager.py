import json

import psycopg2

from src.base_db import BaseDB


class DBManager(BaseDB):
    """
    Класс для работы с СУБД PostgreSQL
    запросы а БД
    """

    def __init__(self, dbname: str, user: str, password: str, host: str = "localhost", port: str = "5432") -> None:
        """
        Инициализация класса DBManager для осуществления запросов к БД
        :param dbname: строка - Имя базы данных
        :param user: строка - Имя пользователя базы данных
        :param password: строка - Пароль базы данных
        :param host: строка - Хост для базы данных
        :param port: строка - Порт для базы данных
        :return: None
        """
        self.conn = psycopg2.connect(dbname=dbname, user=user, password=password, host=host, port=port)
        self.cur = self.conn.cursor()

    def get_companies_and_vacancies_count(self) -> str:
        """
        Метод получения списка всех компаний и количества вакансий у каждой компании.
        :return: json - список всех компаний и количество их вакансий
        """
        with self.conn:
            self.cur.execute(
                """
                select e.name,count(v.vacancy_id) cnt_v
                from employers e
                left join vacancies v on e.id_employer=v.id_employer
                group by e.name
                order by 2 desc
            """
            )
            data = self.cur.fetchall()
            data_dict = [{"name_employer": d[0], "vacancies_cоunt": d[1]} for d in data]
            return json.dumps(data_dict, indent=4)

    def get_all_vacancies(self) -> str:
        """
        Метод получает список всех вакансий с указанием названия компании,
        названия вакансии и зарплаты и ссылки на вакансию.
        :return: json - список всех вакансий
        """
        with self.conn:
            self.cur.execute(
                """
                select distinct e.name as employer_name, v.name as vacancy_name,
                CASE
                    WHEN v.salary_from=0 THEN null
                    WHEN v.salary_from>0 and v.salary_from=v.salary_to THEN CAST(v.salary_from AS VARCHAR)
                    ELSE v.salary_from||'-'||v.salary_to
                END AS salary, v.url, v.salary_from
                from vacancies v
                join employers e on e.id_employer=v.id_employer
                order by 1, 2, v.salary_from desc
            """
            )
            data = self.cur.fetchall()
            data_dict = [{"employer_name": d[0], "vacancy_name": d[1], "salary": d[2], "url": d[3]} for d in data]
            return json.dumps(data_dict, indent=4)

    def get_avg_salary(self) -> float:
        """
        Метод получает среднюю зарплату по вакансиям
        :return: число - средняя зарплата по вакансиям
        """
        with self.conn:
            self.cur.execute(
                """
                select round(avg(salary_to),0) as avg_salary
                from vacancies
                where salary_from > 0
            """
            )
            data = self.cur.fetchall()
            data_dict = [{"avg_salary": d[0]} for d in data]
            return data_dict[0].get("avg_salary", 0.0) or 0.0

    def get_vacancies_with_higher_salary(self, higher_salary: float) -> str:
        """
        Метод получает список всех вакансий, у которых зарплата выше средней по всем вакансиям
        :param higher_salary: число - нижний порог по зарплате
        :return: json - список всех вакансий с зарплатой выше средней
        """
        with self.conn:
            self.cur.execute(
                f"""
                select distinct e.name as employer_name, v.name as vacancy_name,
                CASE
                    WHEN v.salary_from=0 THEN null
                    WHEN v.salary_from>0 and v.salary_from=v.salary_to THEN CAST(v.salary_from AS VARCHAR)
                    ELSE v.salary_from||'-'||v.salary_to
                END AS salary, v.url, v.salary_from
                from vacancies v
                join employers e on e.id_employer=v.id_employer
                where v.salary_from > {higher_salary}
                order by 1, 2, v.salary_from desc
            """
            )
            data = self.cur.fetchall()
            data_dict = [{"employer_name": d[0], "vacancy_name": d[1], "salary": d[2], "url": d[3]} for d in data]
            return json.dumps(data_dict, indent=4)

    def get_vacancies_with_keyword(self, keyword: str) -> str:
        """
        Метод получает список всех вакансий, в названии которых содержатся переданные в метод слова, например python
        :param keyword: строка для поиска по названию
        :return: json - список всех вакансий с зарплатой выше средней
        """
        with self.conn:
            self.cur.execute(
                f"""
                select distinct e.name as employer_name, v.name as vacancy_name,
                CASE
                    WHEN v.salary_from=0 THEN null
                    WHEN v.salary_from>0 and v.salary_from=v.salary_to THEN CAST(v.salary_from AS VARCHAR)
                    ELSE v.salary_from||'-'||v.salary_to
                END AS salary, v.url, v.salary_from
                from vacancies v
                join employers e on e.id_employer=v.id_employer
                where lower(v.name) like lower('%{keyword}%')
                order by 1, 2, v.salary_from desc
            """
            )
            data = self.cur.fetchall()
            data_dict = [{"employer_name": d[0], "vacancy_name": d[1], "salary": d[2], "url": d[3]} for d in data]
            return json.dumps(data_dict, indent=4)
