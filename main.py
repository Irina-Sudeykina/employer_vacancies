import os

from dotenv import load_dotenv
from src.postgres_db import PostgresDB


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
    print(os.getenv("DATABASE_PASSWORD"))
    
    db = PostgresDB(**db_config)


if __name__ == "__main__":
    user_interaction()
