
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
load_dotenv()

file_path = "../fittness.pdf"
loader = PyMuPDFLoader(file_path)
docs = loader.load()
print("docs", type(docs))
# print("docs[0]", docs)

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=100,
    # length_function=len,
    # is_separator_regex=False,
)
texts = text_splitter.split_documents(documents=docs)
print("texts[0]",len(texts))

# embeddings
embeddings_model = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
embeddings = embeddings_model.embed_documents(texts=texts)


vectorstore = FAISS.load_local(embeddings=embeddings, allow_dangerous_deserialization=True)



# retriever
retriever = vectorstore.as_retriever(search_type="mmr", search_kwargs={"k": 3})



llm = init_chat_model("gemini-2.0-flash", model_provider="google_genai")


prompt = ChatPromptTemplate([
    ("system", "You are a helpful AI bot"),
    ("human", "{user_input}"),
])


rag_pipeline = prompt | llm | StrOutputParser()
prompt_value = rag_pipeline.invoke({
        "user_input": "What is your name?"
}
)
print("rag_pipeline",rag_pipeline)


    
    
    




