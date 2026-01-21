import os
from langchain_community.vectorstores import Pinecone
from langchain_community.embeddings import SentenceTransformerEmbeddings
from langchain_community.llms import CTransformers
from langchain.chains import RetrievalQA
from pinecone import Pinecone as PineconeClient, ServerlessSpec
from dotenv import load_dotenv

load_dotenv()

class RagService:
    def __init__(self):
        api_key = os.getenv("PINECONE_API_KEY")
        env = os.getenv("PINECONE_ENV", "us-east-1")
        index_name = os.getenv("PINECONE_INDEX", "jarvis-kb")
        
        self.pc = PineconeClient(api_key=api_key)
        self.embeddings = SentenceTransformerEmbeddings(model_name="all-MiniLM-L6-v2")
        
        existing_indexes = [i.name for i in self.pc.list_indexes()]
        
        if index_name not in existing_indexes:
            self.pc.create_index(
                name=index_name,
                dimension=384,
                metric="cosine",
                spec=ServerlessSpec(cloud="aws", region=env)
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

    def ask(self, query):
        return self.qa_chain.run(query)
