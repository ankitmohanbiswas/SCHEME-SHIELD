import streamlit as st
import sys
import os
import time  

sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from main import evaluate
from PIPELINE.clarification import get_clarification_prompt


# ------------------------------
# PAGE CONFIG
# ------------------------------
st.set_page_config(
    page_title="SchemeShield - Government Scheme Assistant",
    layout="wide"
)

# ------------------------------
# SESSION STATE INIT
# ------------------------------
if "original_input" not in st.session_state:
    st.session_state.original_input = None

if "awaiting_clarification" not in st.session_state:
    st.session_state.awaiting_clarification = False

if "clarification_type" not in st.session_state:
    st.session_state.clarification_type = None

if "current_step" not in st.session_state:
    st.session_state.current_step = 1


# ------------------------------
# HEADER
# ------------------------------
st.title("🛡 SchemeShield")
st.subheader("AI-Powered Government Scheme Compliance Evaluation")


# ------------------------------
# HUMAN FRIENDLY VERDICT DISPLAY
# ------------------------------
def render_verdict(verdict):

    status = verdict.get("status", "UNKNOWN")
    confidence_score = verdict.get("confidence_score", 0)
    explanation = verdict.get("explanation", "No explanation available.")
    severity = verdict.get("severity_level", "LOW")

    # HEADLINE
    if status == "ILLEGAL":
        st.error("🚨 Potential Rule Violation Detected")
    elif status == "HIGH_RISK_SIGNAL":
        st.warning("⚠️ Possible Unofficial Payment or Influence")
    elif status == "LEGAL":
        st.success("✅ No Immediate Violation Detected")
    else:
        st.info("ℹ️ More Information Required")

    # EXPLANATION
    st.markdown("### Assessment Summary")
    st.write(explanation)

    # CONFIDENCE LABEL
    if int(confidence_score) >= 8:
        confidence_label = "High Confidence"
    elif int(confidence_score) >= 5:
        confidence_label = "Moderate Confidence"
    else:
        confidence_label = "Low Confidence"

    st.markdown(f"**Confidence Level:** {confidence_label}")

    # ACTION GUIDANCE
    if status in ["ILLEGAL", "HIGH_RISK_SIGNAL"]:
        st.warning(
            "Recommended Action: Do NOT make unofficial payments. "
            "Verify details with the official government portal or helpline."
        )

    # TECHNICAL DETAILS
    with st.expander("Show Technical Details"):
        st.json(verdict)


# ------------------------------
# INPUT PHASE
# ------------------------------
if not st.session_state.awaiting_clarification:

    user_input = st.text_area(
        "Describe what happened:",
        height=200,
        placeholder="Example: The officer asked for ₹500 processing fee..."
    )

    if st.button("Submit for Evaluation"):

        if not user_input or len(user_input.strip()) < 10:
            st.warning("Please provide more detailed information.")
        else:
            with st.spinner("Analyzing case..."):
                time.sleep(1)
                verdict = evaluate(user_input)

            if verdict.get("status") == "NEEDS_MORE_INO":
                st.session_state.original_input = user_input
                st.session_state.awaiting_clarification = True
                st.session_state.clarification_type = verdict.get("clarification_type", "GENERAL")
                st.rerun()
            else:
                render_verdict(verdict)


# ------------------------------
# CLARIFICATION PHASE
# ------------------------------
else:

    st.markdown("### Additional Information Required")

    question = get_clarification_prompt(st.session_state.clarification_type)
    st.warning(question)

    clarification_answer = st.text_area(
        "Provide clarification:",
        height=150
    )

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Submit Clarification"):
            if not clarification_answer or len(clarification_answer.strip()) < 5:
                st.warning("Please provide more detailed clarification.")
            else:
                with st.spinner("Re-evaluating..."):
                    time.sleep(1)
                    final_verdict = evaluate(
                        st.session_state.original_input,
                        clarification_answer=clarification_answer
                    )

                st.session_state.awaiting_clarification = False
                render_verdict(final_verdict)

    with col2:
        if st.button("Start New Evaluation"):
            st.session_state.awaiting_clarification = False
            st.session_state.original_input = None
            st.session_state.clarification_type = None
            st.rerun()


# ------------------------------
# FOOTER
# ------------------------------
st.markdown("---")
st.caption(
    "SchemeShield provides AI-assisted evaluation based on available guidelines. "
    "For official decisions, consult government authorities."
)