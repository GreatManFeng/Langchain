'''
pydantic 模型结构化输出

'''
from pydantic import BaseModel, Field

from init_llm import deepseek_llm

class Moive(BaseModel):
    title: str = Field(description="标题")
    year:int = Field(description="上映年份")
    director: str = Field(description="电影导演")
    rating: float = Field(description="电影评分")


model_with_struct_outpuit = deepseek_llm.with_structured_output(Moive)

resp = model_with_struct_outpuit.invoke("给我介绍一下电影《银魂》")

print(resp)

