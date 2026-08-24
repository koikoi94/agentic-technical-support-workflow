from src.graph.workflow import build_graph
from src.tools.vector_search import client


graph = build_graph()

result = graph.invoke(
    {
        "user_query": "My API says too many requests. What should I do?"
    }
)

print(result)

client.close()