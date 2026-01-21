# db.py
import struct
import urllib.parse
from sqlalchemy import create_engine
from azure.identity import DefaultAzureCredential

SERVER = "aiagentdbserver.database.windows.net"
DATABASE = "ai_agent_db"

def get_engine():
    credential = DefaultAzureCredential()

    token = credential.get_token(
        "https://database.windows.net/.default"
    ).token

    # token debe ir como bytes
    token_bytes = struct.pack(
        "<I", len(token.encode("utf-16-le"))
    ) + token.encode("utf-16-le")

    params = urllib.parse.quote_plus(
        f"Driver={{ODBC Driver 18 for SQL Server}};"
        f"Server={SERVER};"
        f"Database={DATABASE};"
        f"Encrypt=yes;"
        f"TrustServerCertificate=no;"
        f"LoginTimeout=30;"
    )

    engine = create_engine(
        f"mssql+pyodbc:///?odbc_connect={params}",
        connect_args={
            "attrs_before": {
                1256: token_bytes  # SQL_COPT_SS_ACCESS_TOKEN
            }
        },
        pool_pre_ping=True,
    )

    return engine




