from db_utils import run_query

res = run_query("SELECT TOP 3 * FROM INFORMATION_SCHEMA.TABLES")
print(res)
