import requests
import random

# 1. Генерація випадкового числа від 1 до 100
character_id = random.randint(1, 100)

# 2. Динамічне URL
url = f"https://anapioficeandfire.com/api/characters/{character_id}"

# 3. Запит
response = requests.get(url)

if response.status_code == 200:
    # 4. Парсинг JSON-відповіді
    data = response.json()
    
    # 5. Вивід потрібних полів
    print(f"Дані для персонажа з ID {character_id}:")
    print(f"Ім'я: {data.get('name') or 'Невідомо'}")
    print(f"Стать: {data.get('gender') or 'Невідомо'}")
    print(f"Культура: {data.get('culture') or 'Невідомо'}")
else:
    print(f"Помилка запиту: {response.status_code}")