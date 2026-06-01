from langchain_community.embeddings import DashScopeEmbeddings

#创建模型对象不传model默认用的是text-embeddings-v1
model = DashScopeEmbeddings()

# 不用invoke stream
# embed_query（单次转换）、embed_documents（批量转换）
print(model.embed_query("今天天气真好"))
print(model.embed_documents(["今天天气真好","明天天气不好"]))

