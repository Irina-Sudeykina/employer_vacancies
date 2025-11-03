import json
from typing import Any

import requests

from src.base_api_employer import BaseAPIEmployer


class HeadHunterAPIEmployer(BaseAPIEmployer):
    """
    Класс для работы с API по работодателям HeadHunter
    Класс BaseAPIEmployer является родительским классом
    """

    __url: str
    __headers: dict
    __params: dict
    __employer: dict


    def __init__(self) -> None:
        """
        Иницализация класса HeadHunterAPIVacany
        :return: None
        """
        self.__url = "https://api.hh.ru/employers"
        self.__headers = {"User-Agent": "HH-User-Agent"}
        self.__params = {"text": "", "page": 0, "per_page": 100, "area": 113}
        self.__employer = {}

    @property
    def url(self):
        return self.__url

    @property
    def headers(self):
        return self.__headers

    @property
    def params(self):
        return self.__params

    @property
    def employers(self):
        return self.__employer

    def _load_employers(self, employer_id: str) -> None:
        """
        Приватный метод получения списка вакансий
        :param employer_id: строка - id работодателя
        :return: None
        """
        url = f"{self.url}/{employer_id}"
        response = requests.get(url)

        if response.status_code != 200:
            print(f"Ошибка при получении полных данных о работодателе с id {employer_id}: {response.status_code}")

        data = response.json()
        self.__employer = data

    def get_employers(self, employer_id: str) -> Any:
        """
        Публичный метод получения вакансий в формате JSON
        :param employer_id: строка - id работодателя
        :return: None
        """
        self._load_employers(employer_id)
        return json.dumps(self.__employer, indent=4)
