[Назад](../BUGS.md)

# Bug 7

### Отсутствие проверки валидности строкового значения title

### Описание

> Название места. Может содержать латинские и
кириллические символы, цифры и знаки
препинания. Минимальная длина — 1 символ.
Максимальная длина — 999 символов
 
При этом принимаются значения, которые содержат символы других языков, а также спец. символы помимо знаков препинания

### Шаги воспроизведения 

1. Получить токен авторизации   
2. Отправить запрос c title = 你好 (" ", &$): 

```
curl --location --globoff 'https://regions-test.2gis.com/v1/favorites' \
--header 'Cookie: token=7b717e7454fc46e5966479209b812679' \
--header 'Content-Type: application/x-www-form-urlencoded' \
--data-urlencode 'title=你好' \ 
--data-urlencode 'lat=55.028254' \
--data-urlencode 'lon=82.918501' \
--data-urlencode 'color=GREEN' 
```

### Ожидаемый результат
* Status Code 400 Bad Request

```

```

### Фактический результат
* Status Code 200 OK

```
{
    "id": 1759431670362,
    "title": "你好",
    "lat": -50.706425,
    "lon": 50.706425,
    "color": "GREEN",
    "created_at": "2025-10-02T20:01:10+00:00"
}
```

### Приоритет
* Low

### Окружение
* Postman 11.65.3  
### Скриншот
 ![bug-7](images/bug-7.1.png)     
 ![bug-7](images/bug-7.2.png)    
