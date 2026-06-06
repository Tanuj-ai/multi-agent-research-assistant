import json
import os
from dotenv import load_dotenv

from langchain_google_genai import ChatGoogleGenerativeAI

from state import AgentState

load_dotenv()

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash-lite",
    temperature=0,
    google_api_key=os.getenv("GOOGLE_API_KEY")
)


SYSTEM_PROMPT = """
You are a research planning expert.

Break the given research query into 3-5 specific, searchable sub-tasks.

Each sub-task should be a focused question that can be answered by a web search.

Return ONLY a JSON array of strings:

["sub-task 1", "sub-task 2", "sub-task 3"]
"""


def planner_node(state: AgentState) -> dict:

    query = state["query"]

    try:

       

        for attempt in range(3):

            try:

                response = llm.invoke(...)

                break

            except Exception as e:

                if "RESOURCE_EXHAUSTED" in str(e):

                    wait_time = 60

                    print(
                        f"[WRITER] Rate limited. Waiting {wait_time}s..."
                    )

                    time.sleep(wait_time)

                else:
                    raise e

        content = response.content

        try:

            sub_tasks = json.loads(content)

            if not isinstance(sub_tasks, list):
                raise ValueError(
                    "Output is not a list"
                )

        except Exception:

            print(
                "[PLANNER] Failed to parse JSON. Using fallback."
            )

            sub_tasks = [query]

    except Exception as e:

        print(
            f"[PLANNER ERROR] {e}"
        )

        sub_tasks = [query]

    print(
        f"[PLANNER] Generated {len(sub_tasks)} sub-tasks"
    )

    return {
        "sub_tasks": sub_tasks,
        "next_agent": "supervisor"
    }