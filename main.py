from agents import Agent, Runner, RunContextWrapper, trace, function_tool
from connection import model, config
import rich
import asyncio
from pydantic import BaseModel


class UserInfo(BaseModel):
    user_id: str | int
    user_name: str


user = UserInfo(user_id= 0000, user_name="Abdul Moiz")

@function_tool
def personal_info(wrapper:RunContextWrapper[UserInfo]):
    return wrapper.context


personal_agent = Agent(
    name = "Personal Assistant", instructions="""You are a helper assistant, always use  
    the tool if the query realted to userInfo""", tools=[personal_info]
)

async def main():
    with trace("Context Management"):
        result =  await Runner.run(personal_agent, "What is the user name", 
                                   run_config=config, context=user)
        rich.print(f"My Result: {result.final_output}")
        



if __name__ == "__main__":
    asyncio.run(main())
