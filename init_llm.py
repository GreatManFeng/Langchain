from langchain.chat_models import init_chat_model

from env_utils import DEEPSEEK_KEY, DEEPSEEK_URL

deepseek_llm = init_chat_model(
    model='deepseek-chat',
    model_provider='deepseek',
    api_key=DEEPSEEK_KEY,
    base_url=DEEPSEEK_URL,
)

# resp = deepseek_llm.invoke("Hello,我想买领克08emp 你觉得2026和2027款那个给更好")
#
# print(type(resp))
# print(resp)


