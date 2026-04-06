from langchain_core.messages import HumanMessage
from langchain_core.tools import tool

from init_llm import deepseek_llm

# LLM使用工具的步骤
# 1. 定义工具函数，并绑定
# 2. 与LLM进行对话，LLM返回调用大模型的请求，并不会主动调用工具
# 3. 根据返回及俄国手动处理。并将及俄国告知LLM
# 4. LLM最后生成回复

@tool
def get_weather(city: str) -> str:
    """获取指定城市天气
    Args:
        city: 城是名称
    Returns:
        城市的天气
    """
    return f"{city}的天气是晴朗的，温度是25摄氏度"

# 1 绑定工具
model_bind_tool = deepseek_llm.bind_tools([get_weather])

# 2 返回工会据请求

messages = []
human_messages = HumanMessage(content="苏州的天气")
messages.append(human_messages)

resp = model_bind_tool.invoke(messages)
print(resp)
messages.append(resp)
if resp.tool_calls:
    print("tool")

for tool_cal in resp.tool_calls:
    if tool_cal.get('name') == 'get_weather':
        # 调用工具
        tool_result = get_weather.invoke(tool_cal)
        # print(tool_result)
        # print(type(tool_result))
        # 将工具及俄国告知大模型
        messages.append(tool_result)

resp2 = model_bind_tool.invoke(messages)

print(resp2)