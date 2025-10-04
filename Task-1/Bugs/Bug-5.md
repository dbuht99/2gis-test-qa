[Назад](../BUGS.md)

# Bug 5

### Отсутствие проверки уникальности названия 

### Описание 
Возможно создать запрос с уже существующим названием

*Обсудить с командой, возможно ли завести с тем же названием место или добавить сообщение, что избранное место с таким названием уже существует
### Шаги воспроизведения 

1. Получить токен авторизации   
2. Отправить запрос: 

```
curl --location --globoff 'https://regions-test.2gis.com/v1/favorites' \
--header 'Cookie: token=7b717e7454fc46e5966479209b812679' \
--header 'Content-Type: application/x-www-form-urlencoded' \
--data-urlencode 'title=City' \
--data-urlencode 'lat=40.706425' \
--data-urlencode 'lon=30.706425' \
--data-urlencode 'color=GREEN'
```
3. Отправить запрос c тем же названием, остальные параметры изменить: 

```
curl --location --globoff 'https://regions-test.2gis.com/v1/favorites' \
--header 'Cookie: token=7b717e7454fc46e5966479209b812679' \
--header 'Content-Type: application/x-www-form-urlencoded' \
--data-urlencode 'title=City' \
--data-urlencode 'lat=20.706425' \
--data-urlencode 'lon=15.706425' \
--data-urlencode 'color=RED'
```
### Ожидаемый результат
* Status Code 400 Bad Request *

```
{
    "error": {
        "id": "6d206cf6-0027-458f-ba9c-71fa74a2df4a",
        "message": "Невозможно добавить избранное место с уже существующим названием"
    }
}
```

### Фактический результат
* Status Code 200 ОК

```

```

### Приоритет
* Medium

### Окружение
* Postman 11.65.3  
### Скриншот
 ![bug-5](images/bug-5.1.png)    
 ![bug-5](images/bug-5.2.png)    

