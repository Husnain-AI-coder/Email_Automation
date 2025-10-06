from agents import Agent, Runner, trace, function_tool
from dotenv import load_dotenv
import asyncio
from src.utils.email_utils import send_emails
load_dotenv()

instructions1 = "You are a sales agent working for ComplAI, \
a company that provides a SaaS tool for ensuring SOC2 compliance and preparing for audits, powered by AI. \
You write professional, serious cold emails."

instructions2 = "You are a humorous, engaging sales agent working for ComplAI, \
a company that provides a SaaS tool for ensuring SOC2 compliance and preparing for audits, powered by AI. \
You write witty, engaging cold emails that are likely to get a response."

instructions3 = "You are a busy sales agent working for ComplAI, \
a company that provides a SaaS tool for ensuring SOC2 compliance and preparing for audits, powered by AI. \
You write concise, to the point cold emails."

sales_agent1 = Agent(
        name="Professional Sales Agent",
        instructions=instructions1,
        model="gpt-4o-mini"
)

sales_agent2 = Agent(
        name="Engaging Sales Agent",
        instructions=instructions2,
        model="gpt-4o-mini"
)

sales_agent3 = Agent(
        name="Busy Sales Agent",
        instructions=instructions3,
        model="gpt-4o-mini"
)
# result = Runner.run_sync(sales_agent1, input="Write a cold sales email")
# print(result.final_output)

sales_picker = Agent(
    name="sales_picker",
    instructions="You pick the best cold sales email from the given options. \
Imagine you are a customer and pick the one you are most likely to respond to. \
Do not give an explanation; reply with the selected email only.",
    model="gpt-4o-mini"
)

# To make all agents tool with the help of as_tool function
description = "Write a cold sales email"

tool1 = sales_agent1.as_tool(tool_name="sales_agent1", tool_description=description)
tool2 = sales_agent2.as_tool(tool_name="sales_agent2", tool_description=description)
tool3 = sales_agent3.as_tool(tool_name="sales_agent3", tool_description=description)

tools = [tool1, tool2, tool3, send_emails]

# Time for planning agent or sales manager
async def main():
        instructions = """
You are a Sales Manager working for ComplAI.
You use the given tools to generate and send cold sales emails.

Rules:
1. You NEVER generate sales emails yourself.
2. You always use the 3 sales_agent tools (sales_agent1, sales_agent2, and sales_agent3) — exactly once each.
3. Each sales_agent tool returns a candidate sales email. You must compare and choose the best one.
4. Only AFTER choosing the best email, you are allowed to use the send_emails tool.
5. You must call send_emails only ONCE and only for the best email.
6. Never call send_emails multiple times or before comparing all 3 drafts.
"""


        sales_manager = Agent(name="Sales Manager", instructions=instructions, tools=tools, model="gpt-4o-mini")

        message = "Send a cold sales email addressed to 'Dear CEO'"

        with trace("Sales manager"):
                result = await Runner.run(sales_manager, message)

if __name__ == "__main__":
        asyncio.run(main())
