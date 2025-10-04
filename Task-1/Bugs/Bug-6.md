[Назад](../BUGS.md)

# Bug 6

### Отсутствие проверки регистра поля color

### Описание

> Цвет иконки места. Может принимать значения: BLUE, GREEN, RED, YELLOW

При этом значение color принимается в любом регистре (Blue, blue)

### Шаги воспроизведения 

1. Получить токен авторизации   
2. Отправить запрос c color=blue (Blue): 

```
curl --location --globoff 'https://regions-test.2gis.com/v1/favorites' \
--header 'Cookie: token=7b717e7454fc46e5966479209b812679' \
--header 'Content-Type: application/x-www-form-urlencoded' \
--data-urlencode 'title=City' \
--data-urlencode 'lat=55.028254' \
--data-urlencode 'lon=82.918501' \
--data-urlencode 'color=blue' 
```

### Ожидаемый результат
* Status Code 400 Bad Request

```
{
    "error": {
        "id": "e684c038-fbb8-438a-9750-796a0a5059d7",
        "message": "Параметр 'color' может быть одним из следующих значений: BLUE, GREEN, RED, YELLOW"
    }
}
```

### Фактический результат
* Status Code 200 OK

```
{
    "id": 1759503350139,
    "title": "Glover, Lebsack and Rutherford",
    "lat": 55.028254,
    "lon": 82.918501,
    "color": "blue",
    "created_at": "2025-10-03T15:55:50+00:00"
}
```
### Приоритет
* Low

### Окружение
* Postman 11.65.3  
### Скриншот
 ![bug-6](images/bug-6.1.png)    
 ![bug-6](images/bug-6.2.png)   

### Примечание
Уточнить у команды