# Multi-Agent Research Assistant

A multi-agent AI research assistant built using LangGraph and LangChain.

## Features

- Planner Agent for task decomposition
- Searcher Agent using Tavily Search
- Critic Agent for iterative reflection
- Writer Agent for report generation
- Supervisor Agent for workflow orchestration
- Built with Gemini 2.5 Flash

## Tech Stack

- Python
- LangGraph
- LangChain
- Gemini API
- Tavily Search API

## Architecture

User Query
↓
Supervisor
↓
Planner
↓
Searcher
↓
Critic
↓
Writer
↓
Research Report