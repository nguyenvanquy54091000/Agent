import os
import asyncio
from autogen import OpenAIWrapper
from agent import initialize_agents, config_list
from utils import LOG_LEVEL

manager, userproxy = initialize_agents()

def format_groupchat_messages(messages):
    """Format the raw group chat messages for Gradio display."""
    responses = []
    for msg in messages:
        sender = msg.get("name", "Unknown")
        content = msg.get("content", "")
        # Filter out the initial user message since Gradio already shows it
        if sender != "UserProxy":
            responses.append(f"**[{sender}]**:\n{content}")
    return "\n\n---\n\n".join(responses)

async def a_chat_respond(message, chat_history):
    """Async generator to yield chat responses for Gradio."""
    
    # Check API key configuration
    if len(config_list[0].get("api_key", "")) < 2:
        return "Warning: API Key is missing or too short. Please configure OAI_CONFIG_LIST.json."

    if message.strip().lower().startswith("show file:"):
        filename = message.strip().lower().replace("show file:", "").strip()
        filepath = os.path.join("coding", filename)
        if os.path.exists(filepath):
            return f"File found at: {filepath}"
        return f"File {filename} not found."

    # Clear previous chat history from the agents to start a fresh task
    manager.reset()
    userproxy.reset()

    try:
        # Initiate async chat
        chat_result = await userproxy.a_initiate_chat(
            manager, 
            message=message,
            clear_history=True
        )
        
        # chat_result is an autogen.ChatResult object. Extract the chat history.
        if chat_result and hasattr(chat_result, 'chat_history'):
            formatted_response = format_groupchat_messages(chat_result.chat_history)
            if not formatted_response:
                return "The agents did not produce a response."
            return formatted_response
        else:
            return "Task completed."
            
    except Exception as e:
        return f"**Error during execution**: {str(e)}"