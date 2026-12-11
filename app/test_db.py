from sqlalchemy import text
from app.database import engine

try:
    with engine.connect() as connection:
        result = connection.execute(
            text("SELECT current_database()")
        )

        print("Database connected successfully!")
        print("Database name:", result.scalar())

except Exception as error:
    print("Database connection failed:", error)