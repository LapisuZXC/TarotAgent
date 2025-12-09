from services.agent import get_agent
from langfuse.langchain import CallbackHandler
from langfuse import get_client
import traceback


def main():
    agent = get_agent()
    print("exit для выхода")
    lf = get_client()
    assert lf.auth_check(), "Langfuse auth failed – проверьте ключи и BASE_URL"
    langfuse_callback_handler = CallbackHandler()
    while True:
        user_input = input("Вы: ")
        if user_input.lower() in ("exit", "quit", "q", "й", ":wq", "qa"):
            break
        try:
            print(user_input)
            responce = agent.invoke(
                {"input": user_input}, config={"callbacks": [langfuse_callback_handler]}
            )
            output = responce["output"]
            print("Ассистент: ", output)
        except Exception as e:
            print(f"Ошибка: {e}")
            print("full traceback:")
            traceback.print_exc()
    lf.flush()


if __name__ == "__main__":
    main()
