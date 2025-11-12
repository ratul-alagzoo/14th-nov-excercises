from bs4 import BeautifulSoup
import requests
from typing import List

from interfaces.each_event_type import EachEventType


def b():
    print("Started pulling events...")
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

    all_events: List[EachEventType] = []

    print(f"Fetching {total_pages} pages from {base_url}")
    for page in range(1, total_pages + 1):
        url = f"{base_url}?page={page}"
        res = requests.get(url)
        res.raise_for_status()
        soup = BeautifulSoup(res.text, 'html.parser')
        all_event_blocks = soup.find_all("section", attrs={"class": "img-teaser"})
        for event_block in all_event_blocks:
            title = event_block.find("h3", attrs={"class": "img-teaser__title"})
            date = event_block.find("li", attrs={"class": "img-teaser__additional-info"})
            print(title)
            print(date)
            if date is not None and title is not None:
                all_events.append(EachEventType(title=title.text.strip(), date=date.text.strip()))


    print("Total events: ", len(all_events))
    print("Events are: ")
    for event in all_events:
        print(f"\t{event.title}: {event.date}\n")


