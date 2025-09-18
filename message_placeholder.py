from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

# chat template
chat_template = ChatPromptTemplate([
    ('system','You are a helpful customer support agent'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human','{query}')
])

chat_history = []

# load chat history
with open('chat_history.txt', 'r') as f:
    chat_history.extend(f.readlines())
    
    
print(chat_history)

# chat prompt
prompt = chat_template.invoke({ 'chat_history':chat_history, 'query':'I want to request a refund for my order #12345.' })

print(prompt)