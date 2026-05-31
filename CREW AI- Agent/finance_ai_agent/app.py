import streamlit as st
import time
import os

from dotenv import load_dotenv
from crewai import Agent, Task, Crew, LLM

# -----------------------------------
# LOAD ENV VARIABLES
# -----------------------------------
load_dotenv()

# -----------------------------------
# GROQ LLM
# -----------------------------------
llm = LLM(
    model="groq/llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)

# -----------------------------------
# LOAN AGENT
# -----------------------------------
loan_agent = Agent(
    role="Loan Advisor",
    goal="Help users with loan and EMI queries",
    backstory="""
    You are an expert finance loan advisor.
    You explain loans simply and clearly.
    """,
    verbose=False,
    llm=llm
)

# -----------------------------------
# INVESTMENT AGENT
# -----------------------------------
investment_agent = Agent(
    role="Investment Advisor",
    goal="Suggest investment ideas",
    backstory="""
    You help users with SIPs, stocks,
    mutual funds, and savings plans.
    """,
    verbose=False,
    llm=llm
)

# -----------------------------------
# RISK ANALYST
# -----------------------------------
risk_agent = Agent(
    role="Risk Analyst",
    goal="Analyze financial risks",
    backstory="""
    You analyze debt, spending,
    and financial stability.
    """,
    verbose=False,
    llm=llm
)

# -----------------------------------
# SUPPORT AGENT
# -----------------------------------
support_agent = Agent(
    role="Finance Support Executive",
    goal="Answer finance questions elegantly",
    backstory="""
    You are a premium AI finance assistant.

    Your responses should:
    - Be short
    - Be elegant
    - Be friendly
    - Sound conversational
    - Avoid long paragraphs
    """,
    verbose=False,
    llm=llm
)

# -----------------------------------
# CHATBOT FUNCTION
# -----------------------------------
def finance_chatbot(user_query):

    task = Task(
        description=f"""
        Answer the user's finance question in a:

        - Simple way
        - Elegant way
        - Friendly conversational tone

        Keep response under 6 lines.

        Avoid:
        - Long paragraphs
        - Complex financial terms
        - Very detailed explanations

        User Question:
        {user_query}
        """,

        agent=support_agent,

        expected_output="Short elegant finance response"
    )

    crew = Crew(
        agents=[
            loan_agent,
            investment_agent,
            risk_agent,
            support_agent
        ],

        tasks=[task],

        verbose=False
    )

    result = crew.kickoff()

    return result

# -----------------------------------
# STREAMLIT PAGE CONFIG
# -----------------------------------
st.set_page_config(
    page_title="Finance AI Agent",
    page_icon="💰",
    layout="wide"
)

# -----------------------------------
# CUSTOM CSS
# -----------------------------------
st.markdown("""
<style>

.main {
    background-color: #0E1117;
    color: white;
}

.user-msg {
    background-color: #1E293B;
    padding: 12px;
    border-radius: 15px;
    margin-bottom: 10px;
}

.bot-msg {
    background-color: #111827;
    padding: 15px;
    border-radius: 15px;
    border-left: 5px solid #22C55E;
    margin-bottom: 10px;
}

.title {
    text-align: center;
    font-size: 42px;
    font-weight: bold;
    color: #22C55E;
}

.subtitle {
    text-align: center;
    color: #9CA3AF;
    margin-bottom: 30px;
}

</style>
""", unsafe_allow_html=True)

# -----------------------------------
# TITLE
# -----------------------------------
st.markdown(
    '<p class="title">💰 FINANCE AI AGENT</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>></p>',
    unsafe_allow_html=True
)

# -----------------------------------
# CHAT HISTORY
# -----------------------------------
if "messages" not in st.session_state:
    st.session_state.messages = []

# -----------------------------------
# DISPLAY OLD CHATS
# -----------------------------------
for msg in st.session_state.messages:

    if msg["role"] == "user":

        st.markdown(
            f'<div class="user-msg">🧑 {msg["content"]}</div>',
            unsafe_allow_html=True
        )

    else:

        st.markdown(
            f'<div class="bot-msg">🤖 {msg["content"]}</div>',
            unsafe_allow_html=True
        )

# -----------------------------------
# USER INPUT
# -----------------------------------
query = st.chat_input("Ask your finance question...")

# -----------------------------------
# PROCESS USER QUERY
# -----------------------------------
if query:

    # Save User Message
    st.session_state.messages.append({
        "role": "user",
        "content": query
    })

    # Show User Message
    st.markdown(
        f'<div class="user-msg">🧑 {query}</div>',
        unsafe_allow_html=True
    )

    # AI Spinner
    with st.spinner("💡 Finance AI Agent Thinking..."):

        response = finance_chatbot(query)

    # Typing Animation
    placeholder = st.empty()

    full_response = ""

    for word in str(response).split():

        full_response += word + " "

        placeholder.markdown(
            f'<div class="bot-msg">🤖 {full_response}</div>',
            unsafe_allow_html=True
        )

        time.sleep(0.03)

    # Save AI Response
    st.session_state.messages.append({
        "role": "assistant",
        "content": full_response
    })

# -----------------------------------
# SIDEBAR
# -----------------------------------
with st.sidebar:

    st.title("📊 Finance AI")

    st.markdown("---")

    st.markdown("""
    ### Features

    ✅ Loan Advisor  
    ✅ Investment Advisor  
    ✅ Risk Analysis  
    ✅ EMI Guidance  
    ✅ Credit Score Help  
    ✅ Financial Planning  
    """)

    st.markdown("---")

    st.markdown("### Example Questions")

    st.markdown("""
    - Can I get a home loan?
    - Best SIP investments?
    - How to improve credit score?
    - Calculate EMI for 10 lakh loan
    - Safe investment ideas
    """)

    st.markdown("---")

    # CLEAR CHAT BUTTON
    if st.button("🗑 Clear Chat"):

        st.session_state.messages = []

        st.rerun()