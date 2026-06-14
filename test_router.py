from Routes.tool_router import (
    retrieve
)

intent = retrieve(
    "I want to try your gym"
)

print(intent)