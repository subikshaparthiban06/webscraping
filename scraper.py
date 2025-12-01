import requests
from bs4 import BeautifulSoup
from models import SessionLocal, Movie, engine, Base

# Ensure table exists
Base.metadata.create_all(bind=engine)

URL = "https://www.imdb.com/chart/top/"
HEADERS = {"User-Agent": "Mozilla/5.0"}

def scrape_imdb():
    print("Fetching IMDB Top 250...")

    response = requests.get(URL, headers=HEADERS)
    soup = BeautifulSoup(response.text, "html.parser")

    movies = soup.select("li.ipc-metadata-list-summary-item")

    session = SessionLocal()

    # Clear old data
    session.query(Movie).delete()

    rank = 1

    for m in movies:
        title = m.select_one("h3").text.strip()
        year = m.select_one(".cli-title-metadata-item").text.strip()
        rating = m.select_one("span.ipc-rating-star--rating").text.strip()
        imdb_link = "https://www.imdb.com" + m.select_one("a").get("href")

        poster = m.select_one("img").get("src")

        movie = Movie(
            id=rank,
            title=title,
            year=int(year),
            rating=float(rating),
            imdb_url=imdb_link,
            poster_url=poster
        )

        session.add(movie)
        rank += 1

    session.commit()
    print("Scraping complete! Data saved to imdb.db")


if __name__ == "__main__":
    scrape_imdb()
