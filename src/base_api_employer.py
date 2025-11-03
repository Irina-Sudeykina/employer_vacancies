from abc import ABC, abstractmethod


class BaseAPIEmployer(ABC):
    """
    Абстрактный класс для работы с api по работодателям
    """

    @abstractmethod
    def _load_employers(self, employer_id: str) -> None:
        """
        Абстрактный приватный метод для подключения к api
        :param employer_id: строка - id работодателя
        :return: None
        """
        pass

    @abstractmethod
    def get_employers(self, employer_id: str):
        """
        Абстрактный метод для получения вакансий
        :param employer_id: строка - id работодателя
        :return: None
        """
        pass
