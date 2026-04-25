import uuid
import gradio as gr
from gradio import ChatInterface

from chat import a_chat_respond
from db import save_chat_history, load_chat_history

LOG_LEVEL = "INFO"

# Single default session for local PoC to preserve history across F5 reloads
DEFAULT_SESSION_ID = "local_user_session"

async def respond_with_memory(message, chat_history, session_id):
    """Wrapper around `a_chat_respond` to save history to DB."""
    # chat_history entering here is what Gradio knows about the current UI state.
    # We call our async backend chat processor:
    bot_response = await a_chat_respond(message, chat_history)

    # Now that the chat is successful, update the database.
    # Gradio automatically appends (message, bot_response) to the history displayed in UI.
    new_history = chat_history + [(message, bot_response)]
    save_chat_history(session_id, new_history)

    return bot_response

def load_previous_history(session_id):
    """Load history from the database associated with the session."""
    return load_chat_history(session_id)

with gr.Blocks() as demo:

    # Global session state for the current tab
    session_id_state = gr.State(DEFAULT_SESSION_ID)

    description = gr.Markdown("""
        # Microsoft AutoGen
        ## Multi-agent Conversation
        """)

    chatbot = gr.Chatbot(
        [],
        elem_id="chatbot",
        avatar_images=(
            "../images/human.png",
            "../images/autogen.png",
        ),
        render=False,
        height=600,
    )

    txt_input = gr.Textbox(
        scale=4,
        show_label=False,
        placeholder="Enter text and press enter",
        container=False,
        render=False,
        autofocus=True,
    )

    chatiface = ChatInterface(
        fn=respond_with_memory,
        additional_inputs=[session_id_state],
        chatbot=chatbot,
        textbox=txt_input,
        examples=[
            ["Write a function to calculate Fibonacci ?"],
            ["Write a function to calculate ReLU ?"],
            ["Plot a chart of the last year's stock prices of Microsoft, Google and Apple and save to stock_price.png."],
            ["show file: stock_price.png"],
        ],
    )

    # When the page loads, try to load any existing session data instead of starting empty
    # We use chatiface.chatbot to target the ChatInterface's internal chatbot component
    demo.load(
        fn=load_previous_history,
        inputs=[session_id_state],
        outputs=[chatiface.chatbot]
    )

if __name__ == "__main__":
    demo.launch(share=False, server_name="0.0.0.0", server_port=8090)