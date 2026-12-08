import asyncio
import streamlit as st
from critic_agent import review_travel_plan
from langchain_core.messages import AIMessage, ToolMessage
from travel_agent import run_travel_agent


# Page configuration
st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="🌍",
    layout="wide"
)

# Header
st.title("🌍 Agentic AI Travel Planner")

st.caption(
    "Powered by LangChain, Ollama and MCP"
)

st.divider()

# Sidebar
with st.sidebar:

    st.header("About the assistant")

    st.write(
        "An intelligent travel planning assistant "
        "powered by five external MCP tools."
    )

    st.subheader("Available tools")

    st.markdown("""
    - 📍 Destination Search
    - 💰 Budget Calculator
    - ☀️ Weather Tool
    - 💱 Currency Converter
    - 🧮 Calculator
    """)

    st.info("LLM: Qwen 3.5 — Ollama")

    st.warning(
        "Travel data and exchange rates are simulated."
    )

# User input
query = st.text_area(
    "Describe your trip",
    placeholder=(
        "Plan a 5-day trip to Barcelona "
        "with activities and a budget in MAD."
    ),
    height=120
)

# Execution
if st.button("Plan My Trip", type="primary"):

    if not query.strip():
        st.warning("Please describe your trip.")

    else:
        try:
            with st.spinner("The agent is planning your trip..."):

                response = asyncio.run(
                    run_travel_agent(query)
                )

            messages = response["messages"]

            # Extract tool calls and results
            tool_calls = []
            tool_results = {}

            for message in messages:

                if isinstance(message, AIMessage):
                    tool_calls.extend(message.tool_calls)

                elif isinstance(message, ToolMessage):
                    tool_results[message.tool_call_id] = (
                        message.content
                    )

            # Execution summary
            st.success("Travel plan generated successfully!")

            col1, col2, col3 = st.columns(3)

            col1.metric("Available Tools", 5)
            col2.metric("Tool Calls", len(tool_calls))
            col3.metric("Messages", len(messages))

            st.divider()

            # Display tool calls
            st.subheader("⚙️ Agent Activity")

            if not tool_calls:
                st.info("No external tools were required.")

            for index, call in enumerate(tool_calls, 1):

                with st.expander(
                    f"Tool {index}: {call['name']}"
                ):

                    st.write("Arguments:")
                    st.json(call["args"])

                    st.write("Result:")

                    st.write(
                        tool_results.get(
                            call["id"],
                            "No result available"
                        )
                    )

            st.divider()

            # Final answer
            st.subheader("✈️ Your Travel Plan")

            st.markdown(messages[-1].content)
            # Critic Agent
            st.divider()
            st.subheader("🔍 Critic Agent Review")

            travel_plan = messages[-1].content

            tool_evidence = "\n".join(
                   f"{message.name}: {message.content}"
                  for message in messages
                   if isinstance(message, ToolMessage)
             )

            with st.spinner("The critic is reviewing your plan..."):
 
              review = asyncio.run(
                  review_travel_plan(
                   query,
                travel_plan,
            tool_evidence
                 )
              )

            status = review.strip().splitlines()[0].strip().upper() if review.strip() else ""

            if status == "APPROVED":

                    st.success("Travel plan approved!")

            elif status == "REJECTED":

                    st.warning("Travel plan requires improvements.")

            else:

                    st.info("Review completed without a clear verdict.")

                    st.markdown(review)

        except Exception as error:
            st.error(f"An error occurred: {error}")