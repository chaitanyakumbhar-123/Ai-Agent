```md
# AI Agent Project Versions

## Version 1 (`main` branch)

Basic AI chatbot version built using LangChain and Groq.

### Features
- Basic chatbot
- Simple tool calling
- JSON chat history
- Basic assistant responses
- Beginner AI agent structure

### Limitations
- Weak memory handling
- Tool calling issues
- No proper agent workflow
- Raw tool outputs
- Limited context understanding

---

## Version 2 (`v2-agent` branch)

Improved AI agent version with proper tool execution and memory.

### Added Features
- Gemini integration
- Real weather API integration
- Persistent memory
- Dynamic tool execution
- Natural AI responses after tool usage
- Improved context handling
- LangChain tool decorators

### New Workflow

User → LLM → Tool Call → Execute Tool → Tool Result → LLM → Final Natural Response

### Example

User: What is weather in Pune?

↓ Tool Called

↓ Weather API Fetches Data

↓ LLM Generates Human-like Response

Assistant: The weather in Pune is cloudy with 34°C temperature.

---

# Main Difference

| Version 1 | Version 2 |
|---|---|
| Basic chatbot | Functional AI agent |
| Weak memory | Context-aware memory |
| Raw outputs | Natural responses |
| Basic tools | Dynamic tool execution |
| Groq only | Gemini + APIs |

---

# Summary

Version 1 was a beginner chatbot.

Version 2 is a functional AI agent with:
- memory
- API integration
- intelligent tool calling
- natural response generation
```
