import os
import truststore

truststore.inject_into_ssl()

from typing import List

from dotenv import load_dotenv
from pydantic import BaseModel, Field
from tavily import TavilyClient
from crewai import Agent, Task, Crew, LLM
from crewai.tools import tool

load_dotenv()


def get_secret(name):
    """Read a key from the environment (.env locally) or Streamlit secrets (when hosted)."""
    value = os.getenv(name)
    if value:
        return value
    try:
        import streamlit as st
        return st.secrets.get(name)
    except Exception:
        return None


# ==========================================
# OUTPUT STRUCTURE (used by the web app cards)
# ==========================================

class CarOption(BaseModel):
    car_name: str
    ex_showroom_price: str
    on_road_price: str
    mileage: str
    fuel_type: str
    transmission: str
    best_for: str
    pros: List[str]
    cons: List[str]
    source_urls: List[str]


class CarRecommendations(BaseModel):
    summary: str
    recommendations: List[CarOption] = Field(
        description="The top three recommended cars"
    )
    verification_note: str = Field(
        description="What could not be verified and why"
    )


# ==========================================
# 1. WEB SEARCH TOOL
# ==========================================

@tool("Web Search")
def web_search(query: str) -> str:
    """
    Search the internet for current car prices,
    specifications, reviews and vehicle information.
    """

    api_key = get_secret("TAVILY_API_KEY")

    if not api_key:
        return "Tavily API key is missing."

    try:
        tavily = TavilyClient(api_key=api_key)

        results = tavily.search(
            query=query,
            search_depth="basic",
            max_results=3
        )

        output = []

        for item in results.get("results", []):
            output.append(
                f"""
                Title: {item.get('title', '')}

                Information:
                {item.get('content', '')[:900]}

                Source: {item.get('url', '')}
                """
            )

        if not output:
            return "No search results were found."

        return "\n\n".join(output)

    except Exception as error:
        print("Tavily search error:", error)
        return "Web search is temporarily unavailable."


# ==========================================
# 2. CREATE AI CAR ADVISOR
# ==========================================

def build_crew(needs):

    gemini_key = get_secret("GEMINI_API_KEY")

    if not gemini_key:
        raise ValueError("GEMINI_API_KEY is missing in .env")

    if not get_secret("TAVILY_API_KEY"):
        raise ValueError("TAVILY_API_KEY is missing in .env")

    llm = LLM(
        model="gemini/gemini-3.5-flash-lite",
        api_key=gemini_key,
        temperature=0.2
    )

    car_advisor = Agent(

        role="AI Car Researcher and Advisor",

        goal=(
            "Research suitable cars and recommend "
            "the best three options based on the user's needs."
        ),

        backstory=(
            "You are an experienced automobile research specialist. "
            "You compare vehicle prices, specifications, features, "
            "fuel efficiency and reliability."
        ),

        tools=[web_search],

        llm=llm,

        verbose=False,

        allow_delegation=False,

        max_iter=3,

        max_retry_limit=1,

        max_execution_time=90
    )

    # ==========================================
    # 3. CREATE TASK
    # ==========================================

    car_task = Task(

        description=f"""
        Find the best cars matching these requirements:

        {needs}

        Instructions:

        1. Use the Web Search tool for current information.
        2. Search for a maximum of three relevant results.
        3. Identify suitable car models.
        4. Compare prices and specifications.
        5. Recommend the best three vehicles.
        6. Explain advantages and disadvantages.
        7. Include source URLs.
        8. Clearly distinguish ex-showroom and on-road prices.
        9. Never invent prices or specifications.
        10. Mention when information cannot be verified.

        Keep your recommendation clear and practical.
        """,

        expected_output="""
        A recommendation containing:

        1. Top three recommended cars.
        2. Price information.
        3. Important specifications.
        4. Advantages and disadvantages.
        5. Comparison of the three options.
        6. Source URLs.
        """,

        agent=car_advisor,

        output_pydantic=CarRecommendations
    )

    crew = Crew(

        agents=[car_advisor],

        tasks=[car_task],

        verbose=False
    )

    return crew


# ==========================================
# 4. TERMINAL EXECUTION
# ==========================================

if __name__ == "__main__":

    print("=" * 45)
    print("          AI CAR ADVISOR")
    print("=" * 45)

    needs = input(
        "Tell me your car requirements: "
    )

    print("\nResearching suitable cars...\n")

    try:

        crew = build_crew(needs)

        result = crew.kickoff()

        print("\nRECOMMENDATIONS")
        print("=" * 45)

        print(result)

    except Exception as error:

        print("\nApplication Error:", error)