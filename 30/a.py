from bs4 import BeautifulSoup
import requests
from typing import List

def a():
    base_url = "https://www.graztourismus.at/en/events/event-calendar/top-events"

    total_pages = 1

    try:
        res = requests.get(base_url)
        res.raise_for_status()
        soup = BeautifulSoup(res.text, 'html.parser')

        page_btn_element = soup.find('button', attrs={'class': 'page-link'})
        if page_btn_element is not None:
            total_pages = int(page_btn_element.attrs['data-page'])
    except Exception as ex:
        print(f"Unable to fetch pages from {base_url}.\n Error occurred {ex}")

    event_titles: List[str] = []

    for page in range(1, total_pages + 1):
        url = f"{base_url}?page={page}"
        res = requests.get(url)
        res.raise_for_status()
        soup = BeautifulSoup(res.text, 'html.parser')
        titles = soup.find_all("h3", attrs={"class": "img-teaser__title"})
        event_titles.extend(list(map(lambda el: el.text.strip(), titles)))

    # titles to ignore
    titles_to_ignore = ["event calendar", "culinary events", "congress and exhibition"]
    event_titles = list(filter(lambda el: el not in titles_to_ignore, event_titles))

    print("Total events: ", len(event_titles))
    print("Events are: ")
    for title in event_titles:
        print(title)


