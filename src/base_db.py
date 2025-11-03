from abc import ABC, abstractmethod


class BaseDB(ABC):
    """
    Абстрактный класс для работы с базами данных
    """

    @abstractmethod
    def __init__(self, dbname: str, user: str, password: str, host: str = "localhost", port: str = "5432") -> None:
        """
        Абстрактный метод для подключения к БД
        :param dbname: строка - Имя базы данных
        :param user: строка - Имя пользователя базы данных
        :param password: строка - Пароль базы данных
        :param host: строка - Хост для базы данных
        :param port: строка - Порт для базы данных
        :return: None
        """
        pass
