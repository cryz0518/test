md5_path = "./md5.text"

collection_name = "rag"

persist_directory = "./chroma_db"

chunk_size = 1000
chunk_overlap = 100
separators = ["\n\n", "\n", ".", "!", "?", "。", "！", "？", " ", ""]
max_split_chart_number = 1000 #文本块的最大字符数，超过这个数则分割，没超过不分割