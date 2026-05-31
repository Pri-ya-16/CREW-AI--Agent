import os
from dotenv import load_dotenv

# =========================================================
# LOAD ENV VARIABLES
# =========================================================

load_dotenv()

# =========================================================
# CREWAI IMPORTS
# =========================================================

from crewai import Agent, Task, Crew, Process, LLM

# =========================================================
# CHECK API KEY
# =========================================================

groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    raise ValueError(
        "GROQ_API_KEY not found in .env file"
    )

# =========================================================
# LLM CONFIGURATION
# =========================================================

llm = LLM(
    model="groq/llama-3.1-8b-instant",

    api_key=groq_api_key,

    temperature=0.2,

    max_tokens=1500
)

# =========================================================
# USER INPUT
# =========================================================

topic = input(
    "\nEnter your research topic: "
)

# =========================================================
# RESEARCH AGENT
# =========================================================

research_agent = Agent(

    role="AI Framework Analyst",

    goal=(
        "Research and summarize topics clearly"
    ),

    backstory=(
        "You are an expert AI analyst who explains "
        "technical concepts simply and clearly."
    ),

    llm=llm,

    verbose=True,

    allow_delegation=False,

    memory=False,

    tools=[],

    max_iter=1
)

# =========================================================
# FACT CHECKER AGENT
# =========================================================

fact_checker_agent = Agent(

    role="Technical Fact Checker",

    goal=(
        "Verify information accuracy"
    ),

    backstory=(
        "You validate technical information and "
        "correct inaccuracies."
    ),

    llm=llm,

    verbose=True,

    allow_delegation=False,

    memory=False,

    tools=[],

    max_iter=1
)

# =========================================================
# WRITER AGENT
# =========================================================

writer_agent = Agent(

    role="Technical Report Writer",

    goal=(
        "Create professional markdown reports"
    ),

    backstory=(
        "You are a professional AI technical writer."
    ),

    llm=llm,

    verbose=True,

    allow_delegation=False,

    memory=False,

    tools=[],

    max_iter=1
)

# =========================================================
# TASK 1 — RESEARCH
# =========================================================

research_task = Task(

    description=(
        f"Research and explain the topic: {topic}\n\n"

        "Include:\n"
        "- Introduction\n"
        "- Main concepts\n"
        "- Advantages\n"
        "- Disadvantages\n"
        "- Real-world applications\n"
        "- Future trends\n\n"

        "Keep the explanation concise and clear."
    ),

    expected_output=(
        "Short research summary."
    ),

    agent=research_agent
)

# =========================================================
# TASK 2 — FACT CHECK
# =========================================================

fact_check_task = Task(

    description=(
        "Review the research summary carefully. "
        "Correct inaccurate or misleading information."
    ),

    expected_output=(
        "Verified and corrected summary."
    ),

    agent=fact_checker_agent
)

# =========================================================
# TASK 3 — FINAL REPORT
# =========================================================

writing_task = Task(

    description=(
        "Create a professional markdown report "
        "with headings, bullet points, and conclusion."
    ),

    expected_output=(
        "Final markdown report."
    ),

    agent=writer_agent
)

# =========================================================
# CREW CONFIGURATION
# =========================================================

crew = Crew(

    agents=[
        research_agent,
        fact_checker_agent,
        writer_agent
    ],

    tasks=[
        research_task,
        fact_check_task,
        writing_task
    ],

    process=Process.sequential,

    verbose=True,

    memory=False,

    planning=False,

    max_rpm=1
)

# =========================================================
# MAIN EXECUTION
# =========================================================

def run_crew():

    print("\n" + "=" * 60)

    print("STARTING CREWAI WORKFLOW")

    print("=" * 60 + "\n")

    try:

        result = crew.kickoff()

        print("\n" + "=" * 60)

        print("FINAL OUTPUT")

        print("=" * 60 + "\n")

        print(result)

        # =================================================
        # SAVE OUTPUT
        # =================================================

        filename = "final_report.md"

        with open(
            filename,
            "w",
            encoding="utf-8"
        ) as file:

            file.write(str(result))

        print("\nReport saved successfully!")
        print(f"Saved as: {filename}")

    except Exception as error:

        print("\n" + "=" * 60)

        print("ERROR OCCURRED")

        print("=" * 60 + "\n")

        print(error)

# =========================================================
# RUN PROGRAM
# =========================================================

if __name__ == "__main__":

    run_crew()