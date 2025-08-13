import streamlit as st
from openai import OpenAI
from agents import Agent, Runner, RunConfig, ModelSettings
from openai.types.responses import ResponseTextDeltaEvent
import os
import asyncio

# ------------------------
# API Key setup
# ------------------------
os.environ["OPENAI_API_KEY"] = "your_openai_api_key_here"  # Replace with your actual OpenAI API key

# ------------------------
# Page config
# ------------------------
st.set_page_config(page_title="Max Tokens - Agents SDK Demo", page_icon="🧠", layout="centered")
st.title("🧠 Token Saver with OpenAI Agents SDK")

#  ------------------------
# Sidebar Settings
# ------------------------
st.sidebar.header("⚙️ Model Settings")
default_tokens = 100
max_tokens = st.sidebar.slider("Max tokens", min_value=10, max_value=500, value=default_tokens, step=10)
temperature = st.sidebar.slider("Temperature", 0.0, 1.5, 0.7, 0.1)

st.sidebar.markdown("---")
st.sidebar.info(
    "Lower `max_tokens` = cheaper & shorter output\n"
    "Higher `max_tokens` = longer output & more cost."
)

# ------------------------
# Prompt Input
# ------------------------
prompt = st.text_area(
    "✏️ Enter your content request:",
    placeholder="Example: Write a short marketing pitch for our new coffee product..."
)

# ------------------------
# Session state init
# ------------------------
if "full_text" not in st.session_state:
    st.session_state.full_text = ""

# ------------------------
# Agent Setup
# ------------------------
agent = Agent(
    name="content-writer",
    instructions="You are a creative and concise content writer."
)

# ------------------------
# Generate Button & Streaming Output
# ------------------------
if st.button("🚀 Generate"):
    st.session_state.full_text = ""  # reset for new run

    if not prompt.strip():
        st.warning("Please enter a prompt first.")
    else:
        with st.spinner("Generating..."):
            ms = ModelSettings(max_tokens=max_tokens, temperature=temperature)
            config = RunConfig(model="gpt-4o-mini", model_settings=ms)
            output_placeholder = st.empty()

            # Create and run the async function
            async def stream_content():
                full_content = ""
                stream_complete = False
                
                try:
                    # Use the input parameter directly as per the official docs
                    result = Runner.run_streamed(
                        agent,
                        input=prompt,
                        run_config=config
                    )
                    
                    # Process all events from the stream
                    async for event in result.stream_events():
                        if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
                            if hasattr(event.data, 'delta') and event.data.delta:
                                full_content += event.data.delta
                                # Update session state and display immediately
                                st.session_state.full_text = full_content
                                output_placeholder.markdown(full_content)
                        
                        # Check for stream completion events
                        elif event.type == "stream_done" or event.type == "final_response":
                            stream_complete = True
                    
                    # Stream completed successfully
                    if full_content:
                        stream_complete = True
                                
                except Exception as e:
                    # Only show error if we don't have any content
                    if not full_content:
                        st.error(f"Error during streaming: {str(e)}")
                
                return full_content

            # Run the async function
            try:
                # Use asyncio.run for clean execution
                final_content = asyncio.run(stream_content())
                if final_content:
                    st.session_state.full_text = final_content
                    # Show success only if we have content
                    st.success("✅ Content generated successfully!")
            except Exception as e:
                if not st.session_state.full_text:
                    st.error(f"Failed to generate content: {str(e)}")

# ------------------------
# Final Output
# ------------------------
if st.session_state.full_text:
    st.subheader("📜 Generated Output")
    st.write(st.session_state.full_text)
    st.download_button(
        label="📥 Download Output",
        data=st.session_state.full_text,
        file_name="generated_content.txt",
        mime="text/plain"
    )
    st.balloons()