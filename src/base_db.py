from abc import ABC, abstractmethod


class BaseDB(ABC):
    """
    Абстрактный класс для работы с базами данных
    """

    @abstractmethod
    def __init__(self, dbname: str, user: str, password: str, host: str = "localhost", port: str = "5432") -> None:
        pass
