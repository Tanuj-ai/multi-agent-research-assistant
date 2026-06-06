from agents.writer import writer_node

state = {
    "query": "What are the latest developments in quantum computing in 2024?",

    "messages": [],

    "sub_tasks": [],

    "search_results": [
        {
            "task": "Quantum hardware breakthroughs",

            "findings": """
Google introduced advancements in quantum processors.
IBM announced progress in quantum error correction and scaling quantum systems.
            """,

            "sources": [
                "https://www.ibm.com/quantum",
                "https://quantumai.google/"
            ]
        },

        {
            "task": "Quantum software developments",

            "findings": """
New quantum algorithms and improvements in frameworks like PennyLane and Qiskit emerged in 2024.
            """,

            "sources": [
                "https://pennylane.ai/",
                "https://www.ibm.com/quantum/qiskit"
            ]
        }
    ],

    "critique": "",

    "critique_iterations": 0,

    "final_report": "",

    "next_agent": "",

    "metadata": {}
}


print("Starting Writer Test...\n")

result = writer_node(state)

print("\n" + "=" * 80)
print("WRITER OUTPUT")
print("=" * 80)

print("\nFinal Report:\n")
print(result["final_report"])

print("\nNext Agent:")
print(result["next_agent"])