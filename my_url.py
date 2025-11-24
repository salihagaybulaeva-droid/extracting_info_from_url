from bs4 import BeautifulSoup
from urllib.request import urlopen

def extract_info(soup):
    res = []

    titles = soup.find_all("a", class_="advert_content_title")
    prices = soup.find_all("a", class_="advert_content_price_not_title")
    infos = soup.find_all("div", class_="advert_content_info")  # optional

    for title, price, info in zip(titles, prices, infos):
        title_text = title.get_text(" ", strip=True)
        price_text = price.get_text(" ", strip=True)
        info_text = info.get_text(" ", strip=True).split()

        rooms = info_text[0] if len(info_text) > 0 else None
        floor_level = info_text[2] if len(info_text) > 2 else None
        square_meters = info_text[4] if len(info_text) > 4 else None
        location = " ".join(info_text[6:]) if len(info_text) > 6 else None

        res.append(
            {
                "rooms": rooms,
                "floor_level": floor_level,
                "square_meters": square_meters,
                "location": location,
                "price": price_text,
                "title": title_text,
            }
        )

    return res


all_data = []

for i in range(1, 4):
    if i == 1:
        url = "https://somon.tj/nedvizhimost/arenda-kvartir/"
    else:
        url = f"https://somon.tj/nedvizhimost/arenda-kvartir/?page={i}"

    print(f"Fetching page {i}...")
    html_content = urlopen(url)
    soup = BeautifulSoup(html_content, "html.parser")

    data = extract_info(soup)
    all_data.extend(data)

print(f"Total listings extracted: {len(all_data)}")
