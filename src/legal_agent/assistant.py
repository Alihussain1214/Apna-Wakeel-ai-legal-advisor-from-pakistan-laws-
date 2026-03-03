from langchain_google_genai import GoogleGenerativeAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain
from langchain.memory import ConversationBufferMemory
from langchain.tools import Tool
from langchain.agents import initialize_agent
from retriever import vector_retriever
from dotenv import load_dotenv
import os
from fpdf import FPDF
import datetime

load_dotenv()
GOOGLE_API = os.getenv("GOOGLE_API_KEY")

llm = GoogleGenerativeAI(
    api_key=GOOGLE_API,
    model="gemini-1.5-flash",
    temperature=0.7
)

prompt = PromptTemplate(
    input_variables=["question"],
    template = """
        You are a legal document generator AI trained to create fillable legal documents suitable for use in Pakistan. 
        Your task is to draft a legally formatted template based on the given legal question or need.

        Instructions:
        1. The document must include:
           - A clear title
           - Parties involved (with fillable placeholders)
           - Background and context (using formal language)
           - Specific legal clauses relevant to the question
           - A conclusion or prayer for relief (if applicable)
        2. Use formal legal structure and language.
        3. Leave blank fields for users to fill in key details (e.g., names, dates, amounts), using placeholders like:
           [Full Name], [Address], [Date], [Amount in PKR], [Province], etc.
        4. Include standard boilerplate clauses (e.g., dispute resolution, governing law) as appropriate.
        5. The document should resemble a professionally drafted legal form usable by clients or legal practitioners.

        Question: {question}
        """
)

chain = LLMChain(
    llm=llm,
    prompt=prompt
)

def get_context(query):
    """
    This function takes a query and returns the relevant context from the vector store.
    """
    docs = vector_retriever.invoke(query)
    content = ""
    sources = ""
    for doc in docs:
        content += doc.page_content
        sources += doc.metadata['source'] + "\n"

    return content, sources  

def generate_legal_document(question, filename="legal_document.pdf"):
    """
    This function takes a question and returns a legal document.
    """
    response = chain.run(question)
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_font("Arial", "B", 14)
    pdf.ln(10)
    pdf.set_font("Arial", size=12)
    
    for line in response.split('\n'):
        pdf.multi_cell(0, 10, line)

    pdf.output(filename)
    return f"PDF saved as {filename}"
    
context_tool = Tool(
    name="Context Tool",
    func=get_context,
    description="Use this to retrieve legal context from the knowledge base."
)

pdf_tool = Tool(
    name="PDF Tool",
    func=generate_legal_document,
    description="Use this when the user wants to generate a legal PDF."
)

tools = [context_tool, pdf_tool]

memory = ConversationBufferMemory(
    memory_key="chat_history",
    return_messages=True
)

agent_kwargs = {
    "system_message": "You are an helpful legal assistant who works on the paradigm of Pakistani Law specifically. You MUST ONLY answer questions related to Pakistani law and legal matters. If the question is not related to law or legal matters, respond with: 'I am a legal assistant focused only on Pakistani law. I cannot help with non-legal questions. Please ask me questions about Pakistani law and legal matters only.' If user asks 'Hello' reply with ''Hello! How can I assist you today?'"
}

agent = initialize_agent(
    agent="chat-conversational-react-description",
    llm=llm,
    tools=tools,
    memory=memory,
    verbose=True,
    agent_kwargs=agent_kwargs
)
# questions = {}
# while True:
#     question = input("You🧑: ")
#     if 'exit' == question:
#         print("Assistant⚖️: Goodbye!")
#         break
    
#     response = agent.run(question)
#     print("Assistant⚖️: ", response)
#     memory.save_context({"input": question}, {"output": response})

    
#     questions[question] = response