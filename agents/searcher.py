import os
import time

from dotenv import load_dotenv
from tavily import TavilyClient

from state import AgentState

load_dotenv()

client = TavilyClient(
    api_key=os.getenv(
        "TAVILY_API_KEY"
    )
)


def searcher_node(
    state: AgentState
) -> dict:

    sub_tasks = state[
        "sub_tasks"
    ]

    results = []

    for task in sub_tasks:

        try:

            print(
                f"[SEARCHER] Searching: {task}"
            )

            response = client.search(
                query=task,
                max_results=4,
                include_answer=True,
                include_raw_content=False
            )

            findings = ""

            if response.get(
                "answer"
            ):
                findings = response[
                    "answer"
                ]

            elif response.get(
                "results"
            ):

                findings = "\n".join(
                    [
                        r[
                            "content"
                        ]
                        for r in response[
                            "results"
                        ]
                    ]
                )

            BLOCKED_DOMAINS = [
                "reddit.com",
                "facebook.com",
                "youtube.com",
                "wikipedia.org"
            ]

            filtered_results = []

            for r in response.get(
                "results",
                []
            ):

                url = r["url"]

                if not any(
                    domain in url
                    for domain in BLOCKED_DOMAINS
                ):
                    filtered_results.append(r)

            sources = [
                r["url"]
                for r in filtered_results
            ]

            results.append(
                {
                    "task": task,
                    "findings": findings,
                    "sources": sources
                }
            )

            time.sleep(
                1
            )

        except Exception as e:

            print(
                f"[SEARCHER ERROR] {e}"
            )

    print(
        f"[SEARCHER] Searched {len(sub_tasks)} tasks, found {len(results)} result sets"
    )

    return {
    "search_results": results,
    "critique": "",
    "next_agent": "supervisor"
}