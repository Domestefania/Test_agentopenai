from agent import ask_agent

response = ask_agent("Top 5 vendors by total sales amount")

print("SQL:")
print(response["sql"])
print("\nRESULTS:")
print(response["results"])
print("\nEXPLANATION:")
print(response["explanation"])

