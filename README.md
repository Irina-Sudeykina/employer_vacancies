# Проект "employer_vacancies" - Вакансии работодателей

## Описание:
 Проект "employer_vacancies" - это проект на Python, 
 осуществляющий поиск вакансий для указанного списка работодателей на hh.ru
 
## Установка:
 1. Клонируйте репозиторий:
 ```
 git clone https://github.com/Irina-Sudeykina/employer_vacancies.git
 
 ```

 1. Установите зависимости:
 ```
 pip install -r requirements.txt
 ```

## Использование:
  
 ### class BaseDB(ABC): ###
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


 ###class PostgresDB(BaseDB):###
    """
    Класс для работы с СУБД PostgreSQL
    создание базы и наполнение
    """

    def __init__(self, dbname: str, dbname_start: str, user: str, password: str, host: str = "localhost", port: str = "5432") -> None:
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
    
    def _create_tables(self) -> None:
        """
        Метод для создания таблиц работодателей и вакансий
        """
    
    def insert_data_employers(self, data: dict) -> None:
        """
        Метод для заполнения таблицы работодателей (employers)
        :param data: словарь с данными по работодателю
        :return: None
        """
    
    def insert_data_vacancies(self, data: list[dict]) -> None:
        """
        Метод для заполнения таблицы вакансий (vacancies)
        :param data: словарь с данными по вакансиям
        :return: None
        """


###class DBManager(BaseDB):### 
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

    def get_companies_and_vacancies_count(self) -> str:
        """
        Метод получения списка всех компаний и количества вакансий у каждой компании.
        :return: json - список всех компаний и количество их вакансий
        """

    def get_all_vacancies(self) -> str:
        """
        Метод получает список всех вакансий с указанием названия компании,
        названия вакансии и зарплаты и ссылки на вакансию.
        :return: json - список всех вакансий
        """

    def get_avg_salary(self) -> float:
        """
        Метод получает среднюю зарплату по вакансиям
        :return: число - средняя зарплата по вакансиям
        """
    
    def get_vacancies_with_higher_salary(self, higher_salary: float) -> str:
        """
        Метод получает список всех вакансий, у которых зарплата выше средней по всем вакансиям
        :param higher_salary: число - нижний порог по зарплате
        :return: json - список всех вакансий с зарплатой выше средней
        """
    
    def get_vacancies_with_keyword(self, keyword: str) -> str:
        """
        Метод получает список всех вакансий, в названии которых содержатся переданные в метод слова, например python
        :param keyword: строка для поиска по названию
        :return: json - список всех вакансий с зарплатой выше средней
        """


###def load_id_employers(file_name: str) -> list[str]:### 
    """
    Функция получения списка id отслеживаемых работодателей
    :param file_name: имя файла, содержащего id отслеживаемых работодателей
    :return: список id отслеживаемых работодателей
    """

    
###class BaseAPIEmployer(ABC):### 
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
    
    @abstractmethod
    def get_employers(self, employer_id: str):
        """
        Абстрактный метод для получения вакансий
        :param employer_id: строка - id работодателя
        :return: None
        """


###class HeadHunterAPIEmployer(BaseAPIEmployer):### 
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
    
    def get_employers(self, employer_id: str) -> Any:
        """
        Публичный метод получения вакансий в формате JSON
        :param employer_id: строка - id работодателя
        :return: None
        """


###class BaseAPIVacancy(ABC):###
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
        
    @abstractmethod
    def get_vacancies(self, employer_id: list):
        """
        Абстрактный метод для получения вакансий
        :param employer_id: строка - id работодателя
        :return: None
        """


###class HeadHunterAPIVacancy(BaseAPIVacancy):###
    """
    Класс для работы с API по вакансиям работодателя HeadHunter
    Класс BaseAPIVacany является родительским классом
    """

    __url: str
    __headers: dict
    __params: dict
    __vacancies: list

    def __init__(self) -> None:
        """
        Иницализация класса HeadHunterAPIVacany
        :return: None
        """
    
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
    def vacancies(self):
        return self.__vacancies

    def _load_vacancies(self, employer_id: list) -> None:
        """
        Приватный метод получения списка вакансий
        :param employer_id: строка - id работодателя
        :return: None
        """
    
    def get_vacancies(self, employer_id: list) -> Any:
        """
        Публичный метод получения вакансий в формате JSON
        :param employer_id: строка - id работодателя
        :return: None
        """
        
    def __load_vacancy_description(self, id_vacance: str) -> None:
        """
        Приватный метод получения полной информации по id вакансии
        :param id_vacance: строка - id вакансии
        :return: None
        """
        
    def get_vacancy_description(self, id_vacance: str) -> Any:
        """
        Публичный метод получения полной информации по id вакансии в формате JSON
        :param id_vacance: строка - id вакансии
        :return: None
        """


 ## Лицензия:
 Проект распространяется под [лицензией MIT](LICENSE).
 