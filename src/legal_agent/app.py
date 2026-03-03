import chainlit as cl
from assistant import agent, memory

@cl.on_chat_start
async def start():
    """
    Initialize the chat session and clear history
    """
    # Initialize memory
    memory.clear()

    # Send welcome message
    await cl.Message(
        content="👋 Welcome to Pakistani Legal Assistant! I'm here to help you with legal questions related to Pakistani law.",
    ).send()

@cl.on_message
async def main(message: cl.Message):
    """
    Handle incoming messages
    """
    try:
        # Get response from agent
        response = agent.run(message.content)
        
        # Send the response
        await cl.Message(
            content=response,
        ).send()

        if "legal_document.pdf" in response:
            # Add the generated PDF to the elements
            elements = [
                cl.Pdf(name="Generated Legal Document", display="inline", path="./legal_document.pdf", page=1)
            ]
            await cl.Message(
                content="Here is the generated legal document:",
                elements=elements
            ).send()
        
    except Exception as e:
        await cl.Message(
            content=f"Sorry, I encountered an error: {str(e)}",
        ).send()

if __name__ == "__main__":
    cl.run()