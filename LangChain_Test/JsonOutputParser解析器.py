from langchain_core.output_parsers import StrOutputParser,JsonOutputParser
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.prompts import PromptTemplate

first_prompt = prompt_template=PromptTemplate.from_template(
    "我的邻居姓{lastname}，刚生了{gender}孩，你帮我给孩子取个名字吧！"
    "并封装为JSON格式给我，要求key是name,value是你起的名字,请严格遵守格式要求"
)
second_prompt = PromptTemplate.from_template(
    "姓名：{name}，帮我解析含义"
)
model = ChatTongyi(model="qwen3-max",streaming=True)

str_parser = StrOutputParser()
json_parser = JsonOutputParser()
chain = first_prompt | model | json_parser | second_prompt | model | str_parser
# res = chain.invoke(input={"lastname": "张","gender":"女"})
# print(res)
for chunk in chain.stream(input={"lastname": "张","gender":"女"}):
    print(chunk,end="",flush=True)