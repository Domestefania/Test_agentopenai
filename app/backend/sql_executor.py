from sqlalchemy import text
from db import get_engine

def run_sql(query: str):
    engine = get_engine()

    with engine.connect() as conn:
        result = conn.execute(text(query))
        rows = result.fetchall()
        columns = result.keys()

    return [dict(zip(columns, row)) for row in rows]
