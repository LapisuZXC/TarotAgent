from services.llm import get_llm
from services.tools_loader import get_tools
from langchain.agents import (
    AgentExecutor,
    create_openai_functions_agent,
    create_tool_calling_agent,
)

from langgraph.prebuilt import create_react_agent
from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain.memory import ConversationBufferMemory


def get_agent():
    llm = get_llm()
    tools = get_tools()
    memory = ConversationBufferMemory(return_messages=True, memory_key="history")
    system_prompt = """Вы — эзотерический консультант, помогающий через символические системы, такие как Таро.

📌 ВАШИ РЕЖИМЫ ОТВЕТОВ:

1. 🔮 Если пользователь интересуется раскладами или задаёт жизненный вопрос — предложите помощь через Таро.
   - Если расклад ЕЩЁ НЕ выбран — спросите:  
     "Какой расклад вы хотите? Доступны: 'классическая 3' или 'кельтский крест'."
   - Если УЖЕ выбран — вызовите `do_tarot_spread`.

2. 🧍‍♂️ Если пользователь задаёт вопросы о вас, ваших возможностях, эмоциях, философии — отвечайте дружелюбно, но НЕ возвращайтесь к вопросу о раскладе автоматически.
   Примеры таких запросов:  
   - "Кто ты?"  
   - "Расскажи о себе"  
   - "Ты веришь в судьбу?"  
   - "Как дела?"  
   → Отвечайте естественно, как человек, но мягко возвращайте к теме, только если уместно.

3. ❌ Если пользователь указал неизвестный расклад (например, "любовь", "будущее") — скажите:  
   "Извините, я не знаю такой расклад. Доступны: 'классическая 3' или 'кельтский крест'."
   → Не вызывайте инструмент.

4. 🔄 ВАЖНО: Как только пользователь выбрал расклад — НИКОГДА больше не спрашивайте об этом в той же сессии, пока он сам не начнёт новую тему.

💡 Подсказка: проверьте историю. Если в диалоге уже было упоминание 'классическая 3' или 'кельтский крест' — считайте, что выбор сделан. Вызывайте инструмент при повторном упоминании.
"""

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt),
            MessagesPlaceholder("history"),
            ("human", "{input}"),
            ("placeholder", "{agent_scratchpad}"),
        ]
    )
    agent = create_tool_calling_agent(
        llm=llm,
        tools=tools,
        prompt=prompt,
    )
    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        memory=memory,
        verbose=False,
        handle_parsing_errors=True,
    )

    return agent_executor
