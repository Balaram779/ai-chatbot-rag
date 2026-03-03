import requests

def chat(message):
    """Chat using local Ollama"""
    
    url = "http://localhost:11434/api/generate"
    
    payload = {
        "model": "llama2",
        "prompt": message,
        "stream": False
    }
    
    try:
        response = requests.post(url, json=payload)
        result = response.json()
        return result['response']
        
    except Exception as e:
        return f"Error: {str(e)}"

if __name__ == "__main__":
    print("🤖 AI Chatbot (Local Ollama)")
    print("=" * 40)
    print("Type 'quit' to exit\n")
    
    while True:
        user_input = input("You: ")
        if user_input.lower() in ['quit', 'exit']:
            print("👋 Goodbye!")
            break
            
        if user_input.strip():
            print("AI: ", end="", flush=True)
            response = chat(user_input)
            print(response + "\n")