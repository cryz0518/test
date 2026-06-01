from langchain_community.document_loaders import JSONLoader

loder = JSONLoader(
    file_path="../data/stu_json_lines.json",
    jq_schema=".name",
    text_content=True,  # 告知JSONLoader 我抽取的内容不是字符串
    json_lines=True     # 告知JSONLoader 这是一个JSONLines文件（每一行都是一个独立的标准JSON）
)

data = loder.load()
print(data)