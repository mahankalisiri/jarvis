import os
from langchain_community.vectorstores import Pinecone
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.llms import CTransformers
from langchain.chains import RetrievalQA
from pinecone import Pinecone as PineconeClient

class RagService:
    def __init__(self, pinecone_api_key, pinecone_env, index_name):
        self.pc = PineconeClient(api_key=pinecone_api_key)
        self.embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
        self.index_name = index_name
        
        os.environ["PINECONE_API_KEY"] = pinecone_api_key
        os.environ["PINECONE_ENV"] = pinecone_env

        existing_indexes = [i.name for i in self.pc.list_indexes()]
        
        if index_name not in existing_indexes:
            from pinecone import ServerlessSpec
            self.pc.create_index(
                name=index_name,
                dimension=384,
                metric="cosine",
                spec=ServerlessSpec(cloud="aws", region="us-east-1")
            )
            
        self.docsearch = Pinecone.from_existing_index(index_name, self.embeddings)
        
        self.llm = CTransformers(
            model="TheBloke/Llama-2-7B-Chat-GGUF",
            model_file="llama-2-7b-chat.Q4_K_M.gguf",
            model_type="llama",
            config={'max_new_tokens': 256, 'temperature': 0.5}
        )
        
        self.qa_chain = RetrievalQA.from_chain_type(
            llm=self.llm,
            chain_type="stuff",
            retriever=self.docsearch.as_retriever()
        )

    def add_documents(self, texts):
        self.docsearch.add_texts(texts)

    def ask(self, query):
        return self.qa_chain.run(query)
