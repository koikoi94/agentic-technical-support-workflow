import streamlit as st

from src.graph.multi_issue_workflow import process_support_request


st.set_page_config(
    page_title="AI Technical Support",
    layout="centered",
)


st.title("AI Technical Support Agent")

st.write(
    "Describe your technical issue below. "
    "You can include multiple issues in the same message."
)


user_query = st.text_area(
    "How can we help you?",
    placeholder=(
        "Example: I cannot log in to my account."
    ),
    height=120,
)


if st.button("Ask Support Agent", type="primary"):

    if not user_query.strip():
        st.warning("Please enter a support question.")

    else:

        with st.spinner("Analyzing your issue..."):
            results = process_support_request(user_query)

        st.divider()

        # Show how many issues were detected
        if len(results) == 1:
            st.write("**1 issue detected**")
        else:
            st.write(f"**{len(results)} issues detected**")

        # Display every issue separately
        for index, result in enumerate(results, start=1):

            answer = result["final_answer"]

            st.header(f"Issue {index}")

            #st.subheader("Issue")
            st.write(answer["issue"])

            st.subheader("Likely cause")
            st.write(answer["likely_cause"])

            st.subheader("Recommended actions")

            for action_index, action in enumerate(
                answer["recommended_actions"],
                start=1,
            ):
                st.write(f"{action_index}. {action}")

            st.subheader("Confidence")
            st.write(f"{answer['confidence']:.0%}")

            st.subheader("Escalation")

            if answer["escalation_needed"]:
                st.warning("Human support recommended")
            else:
                st.success("No escalation required")

            # Separator between multiple issues
            if index < len(results):
                st.divider()