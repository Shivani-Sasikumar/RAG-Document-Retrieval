from src.data_loader import load_all_documents
from src.embedding import EmbeddingPipeline
from src.vectorstore import VectorStore
from src.search import RAGRetriever, rag_simple
from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv
load_dotenv()




#Example Usage
if __name__=="__main__":
    docs=load_all_documents("data")
    embedding_pipeline=EmbeddingPipeline()
    
    chunks=embedding_pipeline.chunk_documents(docs)
    chunkvectors=embedding_pipeline.embedded_chunks(chunks)
    vectorstore=VectorStore()
    vectorstore.add_documents(chunks,chunkvectors)
    groq_api_key=os.getenv("GROQ_API_KEY")
    llm=ChatGroq(groq_api_key=groq_api_key,model_name="llama-3.1-8b-instant",temperature=0.1,max_tokens=1024)

    rag_retriever=RAGRetriever(vectorstore,embedding_pipeline)
    answer=rag_simple("what is bioethanol?",rag_retriever,llm)
    print(answer)

    print('DONE')