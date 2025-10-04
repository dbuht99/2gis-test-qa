[Назад](../BUGS.md)

# Bug 2

### Ошибка 500 с валидными координатами (0;0)

### Шаги воспроизведения 

1. Получить токен авторизации   
2. Отправить запрос: 

```
curl --location --globoff 'https://regions-test.2gis.com/v1/favorites' \
--header 'Cookie: token=7b717e7454fc46e5966479209b812679' \
--header 'Content-Type: application/x-www-form-urlencoded' \
--data-urlencode 'title=Forest' \
--data-urlencode 'lat=0' \
--data-urlencode 'lon=0'
```

### Ожидаемый результат
* Status Code 200 OK

```
{
    "id": 1759431449114,
    "title": "Forest",
    "lat": 0,
    "lon": 0,
    "created_at": "2025-10-02T19:58:29+00:00"
}
```

### Фактический результат
* Status Code 500 Internal Server Error

```
500 Internal Server Error

Server got itself in trouble
```

### Приоритет
* High

### Окружение
* Postman 11.65.3
### Скриншот
 ![bug-2](images/bug-2.png)    
