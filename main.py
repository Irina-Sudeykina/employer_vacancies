import json
import os
from io import StringIO

import pandas as pd
from dotenv import load_dotenv

from src.db_manager import DBManager
from src.hh_api_employer import HeadHunterAPIEmployer
from src.hh_api_vacancy import HeadHunterAPIVacancy
from src.postgres_db import PostgresDB
from src.utils import load_id_employers


def user_interaction() -> None:
    """
    Функция для взаимодействия с пользователем
    """
    load_dotenv()
    print("Добро пожаловать!")

    db = PostgresDB(
        dbname=os.getenv("DATABASE_NAME", ""),
        dbname_start=os.getenv("DATABASE_NAME_START", ""),
        user=os.getenv("DATABASE_USER", ""),
        password=os.getenv("DATABASE_PASSWORD", ""),
        host=os.getenv("DATABASE_HOST", ""),
        port=os.getenv("DATABASE_PORT", ""),
    )
    print("База данных и её структура созданы.")

    print("Получаем список id, отслеживаемых работодателей...")
    employers_list = load_id_employers("employers_id_lite.txt")

    print("Получаем информацию по работодателям и записываем в БД...")
    # Создаем экземпляр классов для работы с API
    hh_api_employer = HeadHunterAPIEmployer()

    for employer_id in employers_list:
        # Получаем данные по работодателю
        hh_employer_json = hh_api_employer.get_employers(employer_id)
        hh_employer_data = json.loads(hh_employer_json)
        # Записываем в БД
        db.insert_data_employers(hh_employer_data)
        print(f"Работодатель № {employer_id}, название: {hh_employer_data.get('name')}.")

    print(f"Загружено работодателей: {len(db.employers_id_set)}")
    # Получаем данные по вакансиям работодателей
    hh_api_vacancy = HeadHunterAPIVacancy()
    hh_vacancy_json = hh_api_vacancy.get_vacancies(employers_list)
    hh_vacancy_data = json.loads(hh_vacancy_json)
    # Записываем в БД
    db.insert_data_vacancies(hh_vacancy_data)
    print(f"Загружено вакансий: {len(hh_vacancy_data)}")

    db_sql = DBManager(
        dbname=os.getenv("DATABASE_NAME", ""),
        user=os.getenv("DATABASE_USER", ""),
        password=os.getenv("DATABASE_PASSWORD", ""),
        host=os.getenv("DATABASE_HOST", ""),
        port=os.getenv("DATABASE_PORT", ""),
    )

    v_menu = ""
    while (v_menu != "x") or (v_menu == "") or (not v_menu.isdigit()):
        print("Выбирите действие:")
        print("1 - Выгрузить спискок всех компаний и количество вакансий у каждой компании")
        print(
            "2 - Выгрузить список всех вакансий с указанием названия компании, "
            + "названия вакансии и зарплаты и ссылки на вакансию"
        )
        print("3 - Выгрузить список всех вакансий, у которых зарплата выше средней по всем вакансиям")
        print("4 - Выгрузить получает список всех вакансий, в названии которых содержатся переданные слова")
        print("x - Выйти их программы")

        v_menu = input()
        if v_menu.isdigit():
            match v_menu:
                case "1":
                    join_data = db_sql.get_companies_and_vacancies_count()
                    file_name = "companies_and_vacancies_count"
                case "2":
                    join_data = db_sql.get_all_vacancies()
                    file_name = "all_vacancies"
                case "3":
                    vg_salary = db_sql.get_avg_salary()
                    join_data = db_sql.get_vacancies_with_higher_salary(vg_salary)
                    file_name = "vacancies_with_higher_salary"
                case "4":
                    keyword = input("Введите слова для поиски по названию вакансии: ")
                    join_data = db_sql.get_vacancies_with_keyword(keyword)
                    file_name = f"vacancies_with_{keyword}"
                case "x":
                    break
                case _:  # Default case
                    break
        else:
            break

        json_io = StringIO(join_data)
        df = pd.read_json(json_io)
        df.to_csv(f"data/{file_name}.csv", index=False, encoding="utf-8")
        print("Готово!")


if __name__ == "__main__":
    user_interaction()
