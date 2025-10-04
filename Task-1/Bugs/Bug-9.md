[Назад](../BUGS.md)

# Bug 9

### Превышение продолжительности жизни токена авторизации

### Описание 

> Токен действителен в течение 2000 мс.

При этом избранное место создается после искусственной задержки 2800 мс (+ сетевые задержки)

### Шаги воспроизведения 

1. Получить токен авторизации   
2. Подождать 2800 мс 
3. Отправить запрос: 

```
curl --location --globoff 'https://regions-test.2gis.com/v1/favorites' \
--header 'Cookie: token=7b717e7454fc46e5966479209b812679' \
--header 'Content-Type: application/x-www-form-urlencoded' \
--data-urlencode 'title=City' \
--data-urlencode 'lat=40.706425' \
--data-urlencode 'lon=30.706425' \
--data-urlencode 'color=GREEN'
```

### Ожидаемый результат
* Status Code 401 Unauthorized

```
{
    "error": {
        "id": "3902b91f-c563-4931-8b80-1c476a95e8d0",
        "message": "Передан несуществующий или «протухший» 'token'"
    }
}
```

### Фактический результат
* Status Code 200 OK

```
{
    "id": 1759431670367,
    "title": "City",
    "lat": 40.706425,
    "lon": 30.706425,
    "color": "GREEN",
    "created_at": "2025-10-02T20:01:10+00:00"
}
```

### Приоритет
* Medium

### Окружение
* Postman 11.65.3  
### Скриншот
 ![bug-9](images/bug-9.png)    
