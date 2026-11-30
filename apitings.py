import requests
import logging
import json
from pathlib import Path
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger(__name__)
def extract_posts():
    url = "https://jsonplaceholder.typicode.com/posts"

    response = requests.get(url, timeout=10)
    response.raise_for_status()

    return response.json()

from db_connection import get_connection

def create_table(conn):
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS api_posts (
            post_id INTEGER PRIMARY KEY,
            user_id INTEGER NOT NULL,
            title TEXT NOT NULL
        )
    """)

    conn.commit()
    cursor.close()


# conn = get_connection()
# create_table(conn)
# conn.close()

def load_posts(conn, transformed_posts):
    cursor = conn.cursor()
    cursor.executemany("""
           INSERT INTO api_posts (post_id, user_id, title)
               VALUES (%s, %s, %s)
           ON CONFLICT(post_id)
           DO UPDATE SET user_id = EXCLUDED.user_id, title = EXCLUDED.title
    
    """,[(post["post_id"], post["user_id"], post["title"]) for post in transformed_posts])
    conn.commit()
    cursor.close()

def transform_posts(posts):
    transformed_posts = []
    quarantined_posts = []

    for post in posts:
        if "userId" not in post:
            quarantined_posts.append({
                "record": post,
                "reason": "Missing userID"
            })

        elif "id" not in post:
            quarantined_posts.append({
                "record": post,
                "reason": "Missing postID"
            })

        elif "title" not in post:
            quarantined_posts.append({
                "record": post,
                "reason": "Missing title"
            })

        elif post["title"] is None or post["title"] == "":
            quarantined_posts.append({
                "record": post,
                "reason": "Empty title"
            })

        else:
            transformed_posts.append({
                "post_id": post["id"],
                "user_id": post["userId"],
                "title": post["title"]
            })

    return transformed_posts, quarantined_posts


def validate_transformed_posts(transformed_posts):
    if not transformed_posts:
        raise ValueError("No valid posts to load")

def main():
    logger.info("Starting the pipeline")
    try:
        posts = extract_posts()  # This will raise an exception
        logger.info(f"Extracted {len(posts)} posts from the API")
        # posts = [
        #         {"userId": 1, "id": 1, "title": "Valid post"},
        #         {"userId": 2, "id": 2, "title": ""},
        #         {"userId": 3, "id": 3},
        #         {"userId": 4, "id": 4, "title": "Another valid post"},
        #         {"userId": 5, "title": "Missing ID"}
        #         ]
        transformed_posts, quarantined_posts = transform_posts(posts)

        rejected_counter = len(quarantined_posts)

        logger.info(f"Transformed {len(transformed_posts)} posts")

        validate_transformed_posts(transformed_posts)

        conn = get_connection()

        if quarantined_posts:
                       quarantine_file = Path(__file__).parent / "quarantined_posts.json"
        
                       with open(quarantine_file, "w", encoding="utf-8") as file:
                        json.dump(quarantined_posts, file, indent=4)
        
                        logger.info(
                        f"Saved {len(quarantined_posts)} quarantined posts to {quarantine_file}"
                        )
        

        try:
            create_table(conn)
            load_posts(conn, transformed_posts)
            logger.info(f"Successfully loaded {len(transformed_posts)} posts")
            logger.info(f"Rejected {rejected_counter} posts due to missing or invalid fields")
            print(f"Quarantined posts: {quarantined_posts}")
            rejection_rate = (rejected_counter / (len(transformed_posts) + rejected_counter)) * 100
            logger.info(f"Rejection rate: {rejection_rate:.2f}%")
            

        finally:
            conn.close()
    except Exception:
        logger.exception("Pipeline failed")

if __name__ == "__main__":
    main()




