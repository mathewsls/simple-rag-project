from documents.infrastructure.factories.chat_with_documents_use_case_factory import build_chat_with_documents_use_case
path_input = input("ingrese path del pdf para chatear: ")

use_case = build_chat_with_documents_use_case()
use_case.upload_document(path_input)
print("MATEO BOOK")
while True:
    user_input = input(">>>: ")
    if not user_input.strip():
        continue
    try:
        result = use_case.send_message_to_document(user_input)
        agent_response = result.message
        print(f"Agente: {agent_response}\n")
    except Exception as e:
        print(f"Error: {e}")
