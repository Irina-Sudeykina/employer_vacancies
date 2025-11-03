import os
import json

from dotenv import load_dotenv
from src.hh_api_employer import HeadHunterAPIEmployer
from src.hh_api_vacancy import HeadHunterAPIVacancy
from src.postgres_db import PostgresDB
from src.utils import load_id_employers


def user_interaction() -> None:
    """
    Функция для взаимодействия с пользователем
    """
    load_dotenv()
    db_config = {
        'user': os.getenv('DATABASE_USER'),
        'password': os.getenv('DATABASE_PASSWORD'),
        'host': os.getenv('DATABASE_HOST'),
        'port': os.getenv('DATABASE_PORT'),
        'dbname': os.getenv('DATABASE_NAME'),
        'dbname_start': os.getenv('DATABASE_NAME_START')
    }
    print("Добро пожаловать!")

    db = PostgresDB(**db_config)
    print("База данных и её структура созданы.")

    print("Получаем список id, отслеживаемых работодателей...")
    employers_list = load_id_employers('employers_id.txt')

    print("Получаем информацию по работодателям и записываем в БД...")
    # Создаем экземпляр классов для работы с API
    hh_api_employer = HeadHunterAPIEmployer()

    for employer_id in employers_list:
        # Получаем данные по работодателю
        hh_employer_json = hh_api_employer.get_employers(employer_id)
        hh_employer_data = json.loads(hh_employer_json)
        # print(hh_employer_data.get("id",""), "-", hh_employer_data.get("name",""))
        db.insert_data_employers(hh_employer_data)
        print(f"Работодатель № {employer_id}, название: {hh_employer_data.get('name')}.")

    print(f"Загружено работодателей: {len(db.employers_id_set)}")
    # Получаем данные по вакансиям работодателей
    hh_api_vacancy = HeadHunterAPIVacancy()
    hh_vacancy_json = hh_api_vacancy.get_vacancies(employers_list)
    hh_vacancy_data = json.loads(hh_vacancy_json)
    db.insert_data_vacancies(hh_vacancy_data)
    print(f"Загружено вакансий: {len(hh_vacancy_data)}")

    # print("\nВ БД записана информация по", len(db.employers_id_set), "работодателям")
    # print("\nЗаписано:", len(db.vacancies_id_set), "вакансий")


if __name__ == "__main__":
    user_interaction()
