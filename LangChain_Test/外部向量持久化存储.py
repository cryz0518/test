from langchain_community.document_loaders import CSVLoader
from langchain_community.embeddings import DashScopeEmbeddings
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_chroma import Chroma

#Chroma向量数据库（轻量级）
vector_store = Chroma(
    collection_name="test",#当前向量存储名字
    embedding_function=DashScopeEmbeddings(),#嵌入模型
    persist_directory="chroma_db" #指定数据存放文件夹
)
loader = CSVLoader(
    file_path="../data/info.csv",
    encoding="utf-8",
    source_column="source", # 指定本条数据的来源是哪里
)
docs = loader.load()

#向量存储的新增，删除，检索
vector_store.add_documents(
    documents=docs,  # 被添加的文档，类型：list[Document]
    ids=["id" + str(i) for i in range(1,len(docs)+1)]        # 给添加的文档提供id（字符串）  list[str]
)

#删除
vector_store.delete(["id1","id2"])

#检索
result = vector_store.similarity_search(
    "python是不是简单易学呀",
    3,   # 检索的结果要几个
    filter = {"source": "黑马程序员"} # 过滤条件
)
print(result)