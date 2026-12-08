import requests
from bs4 import BeautifulSoup as BS

URL = 'https://www.tomstore.kg/ru/catalog/noutbuki'

HEADERS = {
    'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/jxl,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7',
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36'
}


def get_html(url):
    response = requests.get(url, headers=HEADERS)
    return response.text


def get_data(html):
    bs = BS(html, 'html.parser')

    laptops = []

    for item in bs.find_all('a', href=True):

        title = item.get_text(strip=True)

        if 'ноутбук' in title.lower() or any(
            brand in title.lower()
            for brand in ['hp', 'acer', 'asus', 'lenovo', 'dell', 'msi']
        ):
            laptops.append({
                'Название': title,
                'Ссылка': item['href']
            })

    return laptops


def parsing():
    html = get_html(URL)
    return get_data(html)


if __name__ == '__main__':
    result = parsing()

    print('Каталог ноутбуков TomStore')
    print('Найдено:', len(result))

    for laptop in result:
        print(laptop)