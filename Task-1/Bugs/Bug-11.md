[Назад](../BUGS.md)

# Bug 11

### Опечатка в описании ошибки к запросу без title

### Шаги воспроизведения 

1. Получить токен авторизации
2. Отправить запрос: 

```
curl --location --globoff 'https://regions-test.2gis.com/v1/favorites' \
--header 'Cookie: token=7b717e7454fc46e5966479209b812679' \
--header 'Content-Type: application/x-www-form-urlencoded' \
--data-urlencode 'lat=40.706425' \
--data-urlencode 'lon=30.706425' \
--data-urlencode 'color=GREEN'
```

### Ожидаемый результат
* Status Code 400 Bad Request

```
{
    "error": {
        "id": "5b8fd1e7-98a2-4c32-ae91-c43e38b94f30",
        "message": "Параметр 'lon' является обязательным"
    }
}
```

### Фактический результат
* Status Code 400 Bad Request

```
{
    "error": {
        "id": "5b8fd1e7-98a2-4c32-ae91-c43e38b94f30",
        "message": "Параметр 'lon' является обзательным"
    }
}
```

### Приоритет
* Low

### Окружение
* Postman 11.65.3  
### Скриншот
 ![bug-11](images/bug-11.png)    
