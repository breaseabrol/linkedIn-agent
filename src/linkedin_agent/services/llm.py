from langchain_groq import ChatGroq 
from linkedin_agent.config import WRITER_MODEL, WRITER_TEMP, CRITIC_MODEL, CRITIC_TEMP

def get_writer() -> ChatGroq:
    writer = ChatGroq(
        model=WRITER_MODEL,
        temperature=WRITER_TEMP,
        max_tokens=None,
        timeout=None,
        max_retries=3
    )
    return writer

def get_critic() -> ChatGroq:
    critic = ChatGroq(
        model=CRITIC_MODEL,
        temperature=CRITIC_TEMP,
        max_tokens=None,
        timeout=None,
        max_retries=3
    )
    return critic

if __name__ == "__main__":
    from dotenv import load_dotenv

    load_dotenv()
    print(get_writer().invoke("Say hello").content)