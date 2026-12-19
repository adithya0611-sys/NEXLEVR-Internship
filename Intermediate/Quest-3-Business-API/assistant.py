import ollama
import requests
import json

API_URL = "http://127.0.0.1:8000"
MODEL = "qwen2.5:3b"


def search_product(name: str) -> list:
    """Search the shop inventory by product name."""
    response = requests.get(
        f"{API_URL}/search",
        params={"name": name},
        timeout=10
    )
    response.raise_for_status()
    return response.json()


def get_products() -> list:
    """Get all products, prices and stock levels."""
    response = requests.get(
        f"{API_URL}/products",
        timeout=10
    )
    response.raise_for_status()
    return response.json()


tools = {
    "search_product": search_product,
    "get_products": get_products
}

print("Electronics Shop AI Assistant")
print("Type exit to quit.\n")

while True:
    question = input("Customer: ")

    if question.strip().lower() == "exit":
        break

    messages = [
        {
            "role": "system",
            "content": (
                "You are an electronics shop assistant. "
                "Always use the available tools to check "
                "product information. Never invent prices "
                "or stock levels. Answer in English."
            )
        },
        {"role": "user", "content": question}
    ]

    response = ollama.chat(
        model=MODEL,
        messages=messages,
        tools=list(tools.values())
    )

    messages.append(response.message)

    if not response.message.tool_calls:
        print("AI: I could not verify the inventory.\n")
        continue

    for call in response.message.tool_calls:
        name = call.function.name
        arguments = call.function.arguments

        print(f"[Function called: {name}]")

        if name in tools:
            try:
                result = tools[name](**arguments)
            except (requests.RequestException, TypeError):
                result = {"error": "Unable to retrieve data"}
        else:
            result = {"error": "Unknown function"}

        print(f"[API response: {result}]")

        messages.append({
            "role": "tool",
            "tool_name": name,
            "content": json.dumps(result)
        })

    final = ollama.chat(
        model=MODEL,
        messages=messages
    )

    print(f"AI: {final.message.content}\n")
