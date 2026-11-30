# import psycopg as pg3
from sqlalchemy import create_engine, text


# conn = pg3.connect(dbname='dvdrental',user='postgres')

# cur=conn.cursor()

# cur.execute('SELECT * FROM film')
# row = cur.fetchmany(3)
# print(row[2])

# Replace username, password, and database_name with your local Postgres details
# If your local Mac user has no password, use: postgresql+psycopg://username@localhost:5432/database_name

# DATABASE_URL = "postgresql+psycopg://postgres@localhost:5432/postgres"
DATABASE_URL = "postgresql+psycopg://postgres@localhost:5432/dvdrental"

engine = create_engine(DATABASE_URL)

# Test the connection
with engine.connect() as connection:
    # result = connection.execute(text("SELECT version();"))
    # print(result.scalar())
    result = connection.execute(text("SELECT * FROM film"))
    for row in result:
        print(row)

# cur.close()
# conn.close()