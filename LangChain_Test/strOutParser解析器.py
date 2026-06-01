from langchain_core.output_parsers import StrOutputParser
from langchain_community.chat_models.tongyi import ChatTongyi
from langchain_core.prompts import PromptTemplate

prompt = prompt_template=PromptTemplate.from_template(
    "我的邻居姓{lastname}，刚生了{gender}孩，你帮我给孩子取个名字吧！简单回答即可"
)
model = ChatTongyi(model="qwen3-max")

parser = StrOutputParser()
chain = prompt | model | parser | model
res = chain.invoke(input={"lastname": "张","gender":"女"})
print(res.content)