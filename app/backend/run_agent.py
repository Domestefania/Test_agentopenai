from agent import ask_agent

sql, results = ask_agent(
    "Which vendors have the highest total sales?"
)

print("SQL GENERATED:")
print(sql)
print("\nRESULTS:")
for r in results:
    print(r)
