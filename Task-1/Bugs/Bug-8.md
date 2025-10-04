[Назад](../BUGS.md)

# Bug 8

### Отсутствие удаления пробелов в начале и конце строки 

###  Описание
Отсутствует удаление пробелов в начале и конце строки,
также не возникает ошибка, если title содержит только пробелы 

### Шаги воспроизведения 

1. Получить токен авторизации   
2. Отправить запрос: 

```
curl --location --globoff 'https://regions-test.2gis.com/v1/favorites' \
--header 'Cookie: token=7b717e7454fc46e5966479209b812679' \
--header 'Content-Type: application/x-www-form-urlencoded' \
--data-urlencode 'title= Sea ' \
--data-urlencode 'lat=40.706425' \
--data-urlencode 'lon=30.706425' \
--data-urlencode 'color=GREEN'
```

### Ожидаемый результат
* Status Code 200 OK

```
{
    "id": 1759533695167,
    "title": "Sea",
    "lat": 40.706425,
    "lon": 30.706425,
    "color": "GREEN",
    "created_at": "2025-10-04T00:21:35+00:00"
}
```

### Фактический результат
* Status Code 200 OK

```
{
    "id": 1759533695167,
    "title": " Sea ",
    "lat": 40.706425,
    "lon": 30.706425,
    "color": "GREEN",
    "created_at": "2025-10-04T00:21:35+00:00"
}
```

### Приоритет
* Low

### Окружение
* Postman 11.65.3  
### Скриншот
 ![bug-8](images/bug-8.1.png)   
 ![bug-8](images/bug-8.2.png)    

### Примечание