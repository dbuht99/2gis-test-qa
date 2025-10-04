[Назад](../BUGS.md)

# Bug 3

### Отсутствие ожидаемой ошибки при lat/lon = NaN

### Шаги воспроизведения 

1. Получить токен авторизации   
2. Отправить запрос: 

```
curl --location --globoff 'https://regions-test.2gis.com/v1/favorites' \
--header 'Cookie: token=7b717e7454fc46e5966479209b812679' \
--header 'Content-Type: application/x-www-form-urlencoded' \
--data-urlencode 'title=Forest' \
--data-urlencode 'lat=NaN' \
--data-urlencode 'lon=NaN'
```

### Ожидаемый результат
* Status Code 400 Bad Request

```
{
    "error": {
        "id": "6d206cf6-0027-458f-ba9c-71fa74a2df4a",
        "message": "Параметр 'lat' должен быть числом"
    }
}
```

### Фактический результат
* Status Code 200 OK

```
{
    "id": 1759498149774,
    "title": "Forest",
    "lat": NaN,
    "lon": NaN,
    "color": "GREEN",
    "created_at": "2025-10-03T14:29:09+00:00"
}
```

### Приоритет
* Low

### Окружение
* Postman 11.65.3
### Скриншот
 ![bug-3](images/bug-3.png)    
### Примечание