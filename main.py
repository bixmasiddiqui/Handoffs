from agents import Agent,Runner
from connection import config
import asyncio
from agents.extensions.handoff_prompt import RECOMMENDED_PROMPT_PREFIX

#order Agent
order_Agent = Agent(
    name = "order_agent",
    instructions="""
    You are an order agent in Burger restaurant.
    When a customer mentions a burger name(like "grill_burger, smoky_burger, beef_burger) You will take
    Example:
    "I want a grill_burger"
    """
)


#waiter Agent
waiter_agent = Agent(
name = "waiter_agent",
instructions="""
you are a waiter in a burger restaurant and provide a list of pizza to the customer.
#BURGER MENU:
# - "grill_burger
# - smoky_burger
# - beef_burger
After showing menu, hand off to order agent to take the order.handoff_description
""",
handoffs=[order_Agent]
)

#welcome Agent
welcome_agent = Agent(
    name = "welcome_agent",
    instructions="""
you are a welcome agent in burger restaurant .
welcome  the customer in burger restaurant.
 ask them to please have a seat.
 hand off to the waiter agent to show the pizza menu.
""",
handoffs=[waiter_agent]
)



#main function
async def main():
    while True:
        msg = input("user: ")
        result = await Runner.run(welcome_agent,msg,run_config=config)
        print(f"\n {result.last_agent.name}:")
        print(result.final_output)


if __name__ == "__main__":
    asyncio.run(main())