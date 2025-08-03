from bs4 import BeautifulSoup


def parse_users(page):
    soup = BeautifulSoup(page, 'html.parser')
    thead = soup.find('thead')
    tbody = soup.find('tbody')
    users = []

    ths = thead.find_all('th')
    header = [th.get_text(strip=True) for th in ths if th.get('data-column')]

    for row in tbody.find_all('tr'):
        tds = row.find_all('td')
        data_tds = [td.get_text(strip=True) for td in tds if td.get('data-type')]
        if len(data_tds) == len(header):
            users.append(dict(zip(header, data_tds)))

    return users