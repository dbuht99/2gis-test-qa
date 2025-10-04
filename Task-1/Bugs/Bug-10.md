[Назад](../BUGS.md)

# Bug 10

### Некорректная ошибка при передаче Infinity/-Infinity в lat/lon

### Описание 
Для значений Infinity/-Infinity в float параметре действуют правила валидации по min/max. Для параметров lat/lon ошибка незначительная, но если float параметр не будет иметь верхней или нижней границы, то это может привести к проблеме 

### Шаги воспроизведения 

1. Получить токен авторизации
2. Отправить запрос: 

```
curl --location --globoff 'https://regions-test.2gis.com/v1/favorites' \
--header 'Cookie: token=7b717e7454fc46e5966479209b812679' \
--header 'Content-Type: application/x-www-form-urlencoded' \
--data-urlencode 'title=Forest' \
--data-urlencode 'lat=Infinity' \
--data-urlencode 'lon=30.706425' \
--data-urlencode 'color=GREEN'
```

### Ожидаемый результат
* Status Code 400 Bad Request

```
{
    "error": {
        "id": "3902b91f-c563-4931-8b80-1c476a95e8d0",
        "message": "Параметр 'lat' должен быть числом"
    }
}
```

### Фактический результат
* Status Code 400 Bad Request

```
{
    "error": {
        "id": "651cb177-0bd4-4cd4-93c2-042cd20e449e",
        "message": "Параметр 'lat' должен быть не более 90"
    }
}
```

### Приоритет
* Low

### Окружение
* Postman 11.65.3  
### Скриншот
 ![bug-10](images/bug-10.png)    
