from langchain_gigachat import GigaChat
from config.setting import settings


def get_llm():
    """Возвращает клиент GigaChat. Мокируемо для тестов."""
    return GigaChat(credentials=settings.auth_key)
