from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_community.chat_models.tongyi import ChatTongyi

chat_prompt_template = ChatPromptTemplate.from_messages(
    [
        ("system","你是一位诗人"),
        MessagesPlaceholder("history"),
        ("human","请再写一首诗"),
     ]
)

history_data = [
    ("human","写一首唐诗"),
    ("ai","锄禾日当午，汗滴禾下土，谁知盘中餐，粒粒皆辛苦。")
]
model = ChatTongyi(model="qwen3-max", streaming=True)
chain = chat_prompt_template | model
#通过链调用invoke
# res = chain.invoke({"history":history_data})
# print(res.content)

for chunk in chain.stream({"history":history_data}):
    print(chunk.content,end="",flush=True)