from dotenv import load_dotenv
import uuid
from graph import graph

load_dotenv()

run_id = str(uuid.uuid4())

result = graph.invoke(
    {
        "query": "Investigate transaction TX123",
        "run_id": run_id
    }
)

print("\nFINAL REPORT\n")
print(result["report"])
