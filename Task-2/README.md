# Инструкция


### Системные требования
- Python 3 [ссылка на скачивание](https://www.python.org/downloads/)
- Менеджер пакетов pip
- Библиотеки: unittest, requests

### Шаги

1. Создать виртуальное окружение

```bash
  python3 -m venv .venv
```

2. Активировать виртуальное окружение

Linux/MacOS
```bash
  source .venv/bin/activate
```

Windows
```shell
  .venv\Scripts\activate
```

3. Установить зависимости 

```bash
  pip install -r requirements.txt
```

4. Запустить тесты

```bash
  python -m unittest
```

### Результат
Результаты выполнения тестов будут выведены в консоли
