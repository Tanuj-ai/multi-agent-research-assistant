import json
import os

from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from state import AgentState

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.3,
    google_api_key=os.getenv(
        "GOOGLE_API_KEY"
    )
)

SYSTEM_PROMPT = """
You are a professional research writer.

Write a comprehensive, well-structured research report based on the provided search results.

Structure:

# Executive Summary
2-3 sentences summarizing the topic.

# Key Findings
- Bullet points with important discoveries.
- Mention sources when possible.

# Detailed Analysis
3-4 detailed paragraphs discussing the findings.

# Conclusion
Summarize the overall research.

# Sources
List all source URLs.

Use markdown formatting.

Ground every claim in the provided search results.
"""
def writer_node(
    state: AgentState
) -> dict:

    try:

        query = state["query"]

        search_results = state[
            "search_results"
        ]

        prompt = f"""
Original Query:
{query}

Search Results:
{json.dumps(search_results, indent=2)}

Generate the final research report.
"""

        response = llm.invoke(
            [
                (
                    "system",
                    SYSTEM_PROMPT
                ),
                (
                    "human",
                    prompt
                )
            ]
        )

        report = response.content

        word_count = len(
            report.split()
        )

        print(
            f"[WRITER] Report generated, {word_count} words"
        )

        return {
            "final_report": report,
            "next_agent": "FINISH"
        }

    except Exception as e:

        print(
            f"[WRITER ERROR] {e}"
        )

        return {
            "final_report":
            "Failed to generate report.",

            "next_agent":
            "FINISH"
        }