from memory import recall_similar, save_incident
from runtime import get_agent_response

def analyze_incident(session_id: str, log: str, severity: str) -> dict:
    
    # Step 1: Recall similar past incidents from memory
    past_incidents = recall_similar(session_id, log)
    
    # Step 2: Build a prompt that includes memory context
    memory_context = ""
    if past_incidents:
        memory_context = "\n\nPast similar incidents and fixes:\n"
        for i, past in enumerate(past_incidents, 1):
            memory_context += f"{i}. {past}\n"

    prompt = f"""You are an expert Site Reliability Engineer.

Analyze this error log and provide:
1. Root cause analysis
2. Specific fix recommendation
3. Prevention steps

Error Log:
{log}
{memory_context}

Respond in this exact format:
ANALYSIS: <what is wrong>
FIX: <exact steps to fix>
PREVENTION: <how to avoid this next time>
"""

    # Step 3: Get response via cascadeflow (smart routing)
    result = get_agent_response(prompt, severity)
    
    # Step 4: Parse the response
    text = result["text"]
    analysis = extract_section(text, "ANALYSIS")
    fix = extract_section(text, "FIX")
    
    # Step 5: Save this incident to memory for next time
    save_incident(session_id, log, fix)

    return {
        "analysis": analysis,
        "suggested_fix": fix,
        "similar_past_incidents": past_incidents,
        "model_used": result["model_used"],
        "cost_usd": result["cost_usd"],
        "memory_updated": True
    }

def extract_section(text: str, label: str) -> str:
    """Pull a labeled section from the agent response."""
    try:
        start = text.index(f"{label}:") + len(f"{label}:")
        end = text.index("\n", start) if "\n" in text[start:] else len(text)
        return text[start:end].strip()
    except ValueError:
        return text.strip()