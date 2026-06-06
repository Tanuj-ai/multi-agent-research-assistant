import json
import os
import traceback
import time
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from state import AgentState

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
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

    import json
    import traceback
    import time

    try:

        query = state["query"]

        search_results = state[
            "search_results"
        ][:3]

        prompt = f"""
Original Query:
{query}

Search Results:
{json.dumps(search_results, indent=2)}

Generate a comprehensive research report.
"""

        response = None

        for attempt in range(3):

            try:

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

                break

            except Exception as e:

                if (
                    "RESOURCE_EXHAUSTED"
                    in str(e)
                ):

                    wait_time = 60

                    print(
                        f"[WRITER] Rate limited. Waiting {wait_time}s..."
                    )

                    time.sleep(
                        wait_time
                    )

                else:

                    raise e

        if response is None:

            return {
                "final_report":
                "Writer failed: Could not generate report after retries.",

                "next_agent":
                "FINISH"
            }

        report = response.content

        word_count = len(
            report.split()
        )

        print(
            f"[WRITER] Report generated, {word_count} words"
        )

        return {
            "final_report":
            report,

            "next_agent":
            "FINISH"
        }

    except Exception as e:

        print(
            "\n=== WRITER ERROR ==="
        )

        traceback.print_exc()

        return {
            "final_report":
            f"Writer failed: {str(e)}",

            "next_agent":
            "FINISH"
        }