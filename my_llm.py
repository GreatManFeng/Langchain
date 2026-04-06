# 模型类
from langchain_deepseek import ChatDeepSeek

from env_utils import DEEPSEEK_KEY, DEEPSEEK_URL

deepseek_llm = ChatDeepSeek(
    api_key=DEEPSEEK_KEY,
    base_url=DEEPSEEK_URL,
    model="deepseek-chat"
)

resp = deepseek_llm.invoke("Hello")

print(type(resp))
print(resp)
# 统一方式

