import streamlit as st

from src.graph.multi_issue_workflow import process_support_request


st.set_page_config(
    page_title="AI Technical Support",
    layout="centered",
)


st.title("AI Technical Support Agent")

st.caption(
    "Agentic support workflow powered by LangGraph, "
    "Qdrant retrieval, structured outputs, and confidence-based routing."
)


if "messages" not in st.session_state:
    st.session_state.messages = []


def display_results(results):

    if len(results) == 1:
        st.success("1 issue detected")
    else:
        st.success(f"{len(results)} issues detected")

    for index, result in enumerate(results, start=1):

        answer = result["final_answer"]

        with st.container(border=True):

            st.subheader(f"Issue {index}: {answer['issue']}")

            st.markdown("Likely cause:")
            st.write(answer["likely_cause"])

            st.markdown("Recommended actions:")

            for action_index, action in enumerate(
                answer["recommended_actions"],
                start=1,
            ):
                st.write(f"{action_index}. {action}")

            st.markdown("Confidence:")

            confidence = answer["confidence"]

            st.progress(confidence)
            st.write(f"{confidence:.0%}")

            st.markdown("Escalation status")

            if answer["escalation_needed"]:
                st.warning("Human support recommended")
            else:
                st.success("No escalation required")


for message in st.session_state.messages:

    if message["role"] == "user":
        with st.chat_message("user"):
            st.write(message["content"])

    else:
        with st.chat_message("assistant"):
            display_results(message["results"])


user_query = st.chat_input(
    "Describe your issue or ask a follow-up question..."
)


if user_query:

    with st.chat_message("user"):
        st.write(user_query)

    conversation_history = []

    for message in st.session_state.messages:

        if message["role"] == "user":
            conversation_history.append(
                {
                    "role": "user",
                    "content": message["content"],
                }
            )

        else:

            for result in message["results"]:

                answer = result["final_answer"]

                conversation_history.append(
                    {
                        "role": "assistant",
                        "content": (
                            f"Issue: {answer['issue']}. "
                            f"Likely cause: {answer['likely_cause']}. "
                            f"Recommended actions: "
                            f"{'; '.join(answer['recommended_actions'])}"
                        ),
                    }
                )

    st.session_state.messages.append(
        {
            "role": "user",
            "content": user_query,
        }
    )

    with st.chat_message("assistant"):

        with st.spinner("Analyzing your request..."):

            results = process_support_request(
                user_query=user_query,
                conversation_history=conversation_history,
            )

        display_results(results)

    st.session_state.messages.append(
        {
            "role": "assistant",
            "results": results,
        }
    )