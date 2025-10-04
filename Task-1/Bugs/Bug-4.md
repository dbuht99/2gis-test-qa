[Назад](../BUGS.md)

# Bug 4

### Отсутствие проверки уникальности запроса 

### Описание
Избранное место создается повторно при полностью совпадающих характеристиках. 
Стоит добавить сообщение, что место уже добавлено в избранное

*Обсудить с командой, считать ли это багом 

### Шаги воспроизведения 

1. Получить токен авторизации   
2. Отправить запрос: 

```
curl --location --globoff 'https://regions-test.2gis.com/v1/favorites' \
--header 'Cookie: token=7b717e7454fc46e5966479209b812679' \
--header 'Content-Type: application/x-www-form-urlencoded' \
--data-urlencode 'title=Forest' \
--data-urlencode 'lat=-50.706425' \
--data-urlencode 'lon=50.706425' \
--data-urlencode 'color=GREEN'
```
3. Отправить запрос из п. 2 повторно

### Ожидаемый результат
* Status Code 400 Bad Request *

```
{
    "error": {
        "id": "6d206cf6-0027-458f-ba9c-71fa74a2df4a",
        "message": "Данное место уже добавлено в избранное"
    }
}
```

### Фактический результат
* Status Code 200 OK

### Приоритет
* Medium

### Окружение
* Postman 11.65.3
### Скриншот
 ![bug-4](images/bug-4.1.png)    
![bug-4](images/bug-4.2.png)   
### Примечание
