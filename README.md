# Transaction Risk Investigation Agent

## Overview

This project demonstrates a multi-agent AI workflow built with LangGraph, OpenAI, ChromaDB, and MCP concepts. The system investigates a potentially suspicious transaction by creating an investigation plan, retrieving relevant policies using Retrieval-Augmented Generation (RAG), making routing decisions, invoking tools, assessing risk, requesting human approval, generating a report, and evaluating the final output.

The project was intentionally designed as a learning platform for modern agentic AI concepts rather than a production fraud detection system.

---

## Architecture

```text
User Request
      ↓
Planner Agent
      ↓
Research Agent (RAG)
      ↓
Decision Agent
     /      \
Simple     Deep Investigation
     \      /
      Tool Agent
          ↓
      MCP Tools
          ↓
      Risk Agent
          ↓
   Human Approval
          ↓
      Report Agent
          ↓
    Evaluation Agent
```

---

## Key Concepts Demonstrated

### Agentic AI

The system uses multiple specialized agents that collaborate to accomplish a goal. Each agent owns a specific responsibility and passes state to downstream agents.

### Multi-Agent Architecture

Agents include:

* Planner Agent
* Research Agent
* Decision Agent
* Tool Agent
* Risk Agent
* Human Review Agent
* Report Agent
* Evaluation Agent

### LangGraph Orchestration

LangGraph is used to:

* Maintain workflow state
* Route execution between agents
* Support conditional branching
* Coordinate agent execution

### Planning

The Planner Agent converts a user request into a structured investigation plan before execution begins.

### Retrieval-Augmented Generation (RAG)

The Research Agent:

1. Embeds policy documents
2. Stores embeddings in ChromaDB
3. Performs semantic similarity search
4. Retrieves relevant policies
5. Supplies retrieved context to downstream agents

### Vector Database

ChromaDB is used as the vector store for policy retrieval.

### Conditional Routing

The Decision Agent determines whether an investigation should follow a simple or deep investigation path.

Structured output is used to return:

```json
{
  "route": "simple"
}
```

or

```json
{
  "route": "deep"
}
```

LangGraph conditional edges dynamically route execution.

### Tool Calling

The Tool Agent uses LLM tool-calling capabilities to determine which tools should be invoked.

Example tools:

* get_transaction()
* get_customer_profile()

### MCP (Model Context Protocol)

Tools are exposed through an MCP server and discovered through an MCP client.

This demonstrates:

* Standardized tool interfaces
* Tool discovery
* Separation between agent orchestration and tool execution

### Structured Outputs

Pydantic models are used to enforce schemas for agent outputs.

Benefits include:

* Reliability
* Validation
* Reduced parsing errors
* Easier downstream processing

### Human-in-the-Loop

Before finalizing recommendations, the workflow pauses for human approval.

Example:

```text
Approve recommendation? (y/n)
```

This demonstrates enterprise AI governance and safety controls.

### Evaluation

An Evaluation Agent reviews the final report and verifies:

* Evidence was cited
* Retrieved policies were used
* Recommendations are supported by available data

---

## State Management

The system uses a shared LangGraph state object.

Example fields include:

```python
query
plan
retrieved_docs
route
tool_results
transaction_data
risk_assessment
human_approved
report
evaluation
run_id
```

Each agent reads and updates relevant portions of the state.

---

## Monitoring and Auditability

The system includes:

### Run IDs

Each workflow execution is assigned a unique UUID.

Example:

```text
run_id = "a4f7f1e0..."
```

### Structured Logging

Each agent logs:

* Node name
* Input state
* Output state
* Timestamp
* Run ID

### Traceability

The complete execution path can be reconstructed from logs, including:

* Retrieved documents
* Tool calls
* Routing decisions
* Human approvals
* Final recommendations

This mirrors observability requirements commonly found in regulated financial environments.

---

## Technologies Used

* Python
* LangGraph
* LangChain
* OpenAI API
* ChromaDB
* MCP (Model Context Protocol)
* Pydantic
* dotenv

---

## Example Workflow

User Request:

```text
Investigate transaction TX123
```

Workflow:

1. Planner Agent creates investigation plan
2. Research Agent retrieves relevant policies
3. Decision Agent selects investigation path
4. Tool Agent retrieves transaction and customer data
5. Risk Agent assesses risk
6. Human reviewer approves or rejects recommendation
7. Report Agent generates final report
8. Evaluation Agent validates output quality

---

## Future Enhancements

Potential improvements include:

* Supervisor agent architecture
* Multi-MCP server support
* LangSmith tracing
* Kafka event streaming
* Persistent checkpointing
* Human approval UI
* Advanced evaluation metrics
* Hybrid search (keyword + vector retrieval)
* RBAC-aware document filtering
* Production deployment on Kubernetes
