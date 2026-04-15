import requests
import os

API_KEY = "API_KEY"  # Replace with your actual API key
HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

def start_conversation():
    url = "https://api.openai.com/v1/conversations"
    response = requests.post(url, headers=HEADERS)
    return response.json()["id"]

def get_history(conv_id):
    url = f"https://api.openai.com/v1/conversations/{conv_id}/items"
    response = requests.get(url, headers=HEADERS)
    return response.json()["data"]


conv_id = start_conversation()
print(f"Conversation Started! ID: {conv_id}")
print("Type 'exit' to end the chat.\n")

while True:
    user_input = input("You: ")
    
    if user_input.lower() in ['exit', 'quit']:

        print("\n--- Full Chat History ---")
        history = get_history(conv_id)
        for item in reversed(history): 
            role = item['role']
            content = item['content'][0].get('text') or item['content'][0].get('input_text')
            print(f"{role.upper()}: {content}")
        break

    payload = {
        "model": "gpt-4o-mini",
        "input": user_input,
        "conversation": conv_id
    }

    response = requests.post(
        url="https://api.openai.com/v1/responses",
        headers=HEADERS,
        json=payload
    )

    if response.status_code == 200:
        ai_response = response.json()['output'][0]["content"][0]["text"]
        print(f"AI: {ai_response}\n")
    else:
        print(f"Error: {response.status_code} - {response.text}")