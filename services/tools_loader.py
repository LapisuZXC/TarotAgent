from langchain.tools import tool
from typing import Literal
from domains.tarot.engine import TarotEngine
from langfuse import observe
from langchain_gigachat.tools.giga_tool import giga_tool


@observe()
def get_tools():
    tools = list()
    tools.append(do_tarot_spread)
    return tools


@giga_tool()
def do_tarot_spread(
    spread_name: Literal["классическая 3", "кельтский крест"] = "классическая 3",
) -> str:
    """Инструмент: выполняет расклад
    args:  spread_name: Literal["классическая 3", "кельтский крест"] = "классическая 3"
    """
    engine = TarotEngine()
    return engine.perform_spread(spread_name)
