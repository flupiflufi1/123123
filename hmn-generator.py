from os import system
system('pip3 install fake-useragent requests')
import requests
from fake_useragent import UserAgent

root_url = 'https://hidemy.io'
demo_url = root_url + '/ru/demo/'

ua = UserAgent()
headers = {'User-Agent': ua.random}

try:
    demo_page = requests.get(demo_url, headers=headers)
except Exception as e:
    print('Ошибка доступа к сайту!')

if 'Ваша электронная почта' in demo_page.text:
    email = input('Введите электронную почту для получения тестового периода: ')

    response = requests.post('https://hidemy.io/ru/demo/success/', data={
        "demo_mail": f"{email}"
    }, headers=headers)

    if 'Ваш код выслан на почту' in response.text:
        confirm = input('Введите полученную ссылку для подтверждения e-mail адреса: ')

        while True:
            try:
                response = requests.get(confirm, headers=headers)
                if 'Спасибо' in response.text:
                    print('Почта подтверждена. Код отправлен на вашу почту!')
                    break
                else:
                    confirm = input('Ссылка невалидная, повторите попытку: ')
            except:
                confirm = input('Ссылка невалидная, повторите попытку: ')
                continue

    else:
        print('Указанная почта не подходит для получения тестового периода ')

else:
    print('Невозможно получить тестовый период')
