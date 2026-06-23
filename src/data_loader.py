from pathlib import Path
from typing import List,Any
from langchain_community.document_loaders import PyPDFLoader, TextLoader,CSVLoader, Docx2txtLoader, JSONLoader
from langchain_community.document_loaders.excel import UnstructuredExcelLoader



def load_all_documents(data_dir:str) -> list[Any]:
    "load all supported files into langchain document - PDF, TXT, Excel, Word, JSON, CSV"
    data_path=Path(data_dir).resolve()
    print(f"[DEBUG] Data Path : {data_path}")
    documents=[]

    #Load PDF Files
    pdf_files=list(data_path.glob("**/*.pdf"))
    print(f"[DEBUG]: Total pdf files found {len(pdf_files)}")
    for pdf_file in pdf_files:
        try:
            loader=PyPDFLoader(pdf_file)
            loaded=loader.load()
            print(f"[DEBUG] loaded {len(loaded)} PDF docs from {pdf_file.name}")
            documents.extend(loaded)
        except Exception as e:
            print(f"[ERROR] Failed to load PDF{pdf_file} : {e}")
    return documents 

    #Load TXT Files
    #Load CSV Files
    #Load Excel Files