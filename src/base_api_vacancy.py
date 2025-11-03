from abc import ABC, abstractmethod


class BaseAPIVacancy(ABC):
    """
    Абстрактный класс для работы с api по вакансиям работодателя
    """

    @abstractmethod
    def _load_vacancies(self, employer_id: list) -> None:
        """
        Абстрактный приватный метод для подключения к api
        :param employer_id: строка - id работодателя
        :return: None
        """
        pass

    @abstractmethod
    def get_vacancies(self, employer_id: list):
        """
        Абстрактный метод для получения вакансий
        :param employer_id: строка - id работодателя
        :return: None
        """
        pass
