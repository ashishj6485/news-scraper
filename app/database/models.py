from app.database.connection import get_connection

def save_article(article, keyword):
    conn = get_connection()
    cursor = conn.cursor()

    query = """
    INSERT INTO articles
    (source, title, url, published_at, keyword)
    VALUES (%s, %s, %s, %s, %s)
    """

    cursor.execute(
        query,
        (
            article["source"],
            article["title"],
            article["url"],
            article["published_at"],
            keyword
        )
    )

    conn.commit()
    cursor.close()
    conn.close()
