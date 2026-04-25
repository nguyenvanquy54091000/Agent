import autogen
from autogen import UserProxyAgent, AssistantAgent
from autogen.code_utils import extract_code
import os
from dotenv import load_dotenv

load_dotenv()

TIMEOUT = 120

config_list = autogen.config_list_from_json("./OAI_CONFIG_LIST.json")

def _is_terminating(message):
    if isinstance(message, dict):
        message = message.get("content")
        if message is None:
            return False

    cb = extract_code(message)
    contain_code = False
    for c in cb:
        if c[0] == "python":
            contain_code = True
            break
    return not contain_code

def initialize_agents():
    user_proxy = UserProxyAgent(
        name="UserProxy",
        system_message="A human admin interacting with the group. Execute code if provided. Reply 'TERMINATE' if the task has been solved at full satisfaction.",
        human_input_mode="NEVER", # "TERMINATE" if you want human in the loop
        is_termination_msg=_is_terminating,
        max_consecutive_auto_reply=10,
        code_execution_config={"work_dir": "coding", "use_docker": True, "timeout": TIMEOUT},
    )

    planner = AssistantAgent(
        name="Planner",
        system_message="""Planner. Given a task, please determine what information is needed to complete the task.
        Please note that the information will all be retrieved using Python code. Please only suggest information that can be retrieved using Python code.
        After each step is done by others, check the progress and instruct the remaining steps.
        If a step fails, try to workaround.
        """,
        llm_config={
            "timeout": TIMEOUT,
            "config_list": config_list,
        },
    )

    coder = AssistantAgent(
        name="Coder",
        system_message="""Coder. You are a senior Python developer.
        Write python code to solve the tasks proposed by the Planner.
        Wrap the code in a code block that specifies the script name and type.
        You must indicate the script type in the code block.
        The user cannot provide any other feedback or perform any other action beyond executing the code you suggest.
        The user can't modify your code. So do not suggest incomplete code which requires users to modify.
        Don't use a code block if it's not intended to be executed by the user.
        """,
        llm_config={
            "timeout": TIMEOUT,
            "config_list": config_list,
        },
    )

    reviewer = AssistantAgent(
        name="Reviewer",
        system_message="""Reviewer. You are a senior QA engineer. 
        Review the code provided by the Coder. Ensure it meets the requirements and is bug-free.
        If there are issues, point them out clearly. If the code is good and the user executes it successfully, append 'TERMINATE' to end the chat.
        """,
        llm_config={
            "timeout": TIMEOUT,
            "config_list": config_list,
        },
    )

    # Tool Registration
    from autogen import register_function
    from tools import calculate_expression, search_text_in_file
    from autogen.agentchat.contrib.retrieve_user_proxy_agent import RetrieveUserProxyAgent
    
    # ---------------- RAG Implementation ----------------
    # Create the RAG agent that will parse documents using ChromaDB
    rag_proxy = RetrieveUserProxyAgent(
        name="RAG_Proxy",
        is_termination_msg=_is_terminating,
        human_input_mode="NEVER",
        max_consecutive_auto_reply=3,
        retrieve_config={
            "task": "qa",
            "docs_path": ["docs"], # Point this to the folder with PDFs/TXTs
            "custom_text_types": ["txt", "pdf", "docx"],
            "chunk_token_size": 2000,
            "model": config_list[0]["model"],
            "client": autogen.OpenAIWrapper(config_list=config_list),
            "get_or_create": True,
        },
        code_execution_config=False,  # Disable code execution for this specific agent
    )
    # ----------------------------------------------------

    # The Coder can *call* the tools, and the UserProxy will *execute* them
    register_function(
        calculate_expression,
        caller=coder,
        executor=user_proxy,
        description="A tool that can safely evaluate mathematical expressions."
    )
    
    register_function(
        search_text_in_file,
        caller=coder,
        executor=user_proxy,
        description="A tool to search for a specific keyword within a specified file path."
    )

    groupchat = autogen.GroupChat(
        agents=[user_proxy, planner, coder, reviewer, rag_proxy], 
        messages=[], 
        max_round=20
    )
    
    manager = autogen.GroupChatManager(
        groupchat=groupchat, 
        llm_config={
            "timeout": TIMEOUT,
            "config_list": config_list,
        }
    )

    return manager, user_proxy