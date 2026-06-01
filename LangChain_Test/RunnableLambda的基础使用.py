from langchain_core.output_parsers import StrOutputParser
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.prompts import PromptTemplate
from langchain_core.runnables import RunnableLambda

my_func = RunnableLambda(lambda ai_msg:{"name":ai_msg.content})

first_prompt = prompt_template=PromptTemplate.from_template(
    "我的邻居姓{lastname}，刚生了{gender}孩，你帮我给孩子取个名字吧！只需要名字即可，不需要其他信息"
)
second_prompt = PromptTemplate.from_template(
    "姓名：{name}，帮我解析含义"
)
model = ChatTongyi(model="qwen3-max",streaming=True)

str_parser = StrOutputParser()

chain = first_prompt | model | my_func | second_prompt | model | str_parser
# res = chain.invoke(input={"lastname": "张","gender":"女"})
# print(res)
for chunk in chain.stream(input={"lastname": "张","gender":"女"}):
    print(chunk,end="",flush=True)