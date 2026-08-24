from src.agents.router import route_intent


state = {
    "user_query": "My API keeps returning HTTP 429 errors."
}

result = route_intent(state)

print(result)