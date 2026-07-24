from groq import Groq
client = Groq(api_key = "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")
print("Hello, how are you?")
print("Chatbot : type 'quit', 'bye' to stop \n")
while True: 
    user_input = input("You:")
    if user_input.lower() in ['quit', 'bye']:
        print("Chatbot: Goodbye!")
        break
    stream = client.chat.completions.create(
        model = "llama-3.3-70b-versatile",
        messages= [
            {"role": "system", "content" : "you are a helpful assistant."},
            {"role": "user", "content" : user_input}
        ],
        stream = True
    )
    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)

    print()