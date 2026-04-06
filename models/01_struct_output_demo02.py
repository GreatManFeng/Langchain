'''
typeddict 模型结构化输出

'''
from typing import TypedDict, Annotated

from pydantic import BaseModel, Field

from init_llm import deepseek_llm

class Moive(TypedDict):
    title: str = Annotated[str, "电影标题"]
    year:int = Annotated[int, "上映年份"]
    director: str = Annotated[str, "电影导演"]
    rating: float = Annotated[str, "电影评分"]


model_with_struct_outpuit = deepseek_llm.with_structured_output(Moive)

resp = model_with_struct_outpuit.invoke("给我介绍一下电影《银魂》")

print(resp)

