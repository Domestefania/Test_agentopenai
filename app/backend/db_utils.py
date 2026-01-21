from db import get_engine
from sqlalchemy import text

def run_query(sql: str):
    engine = get_engine()
    with engine.connect() as conn:
        result = conn.execute(text(sql))
        rows = result.fetchall()
        columns = result.keys()
    return [dict(zip(columns, row)) for row in rows]

