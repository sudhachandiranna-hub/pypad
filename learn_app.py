import streamlit as st

from ollamacall import stream_topic_lesson, warm_up_model

st.set_page_config(page_title="PyPad Learn", page_icon=":material/school:", layout="wide")

TOPICS = [
    "Variables",
    "Data Types",
    "Operators",
    "If Else",
    "Loops",
    "Functions",
    "Lists",
    "Tuples",
    "Dictionaries",
    "Sets",
]

TOPIC_ICONS = {
    "Variables": "label",
    "Data Types": "category",
    "Operators": "calculate",
    "If Else": "alt_route",
    "Loops": "loop",
    "Functions": "functions",
    "Lists": "list",
    "Tuples": "lock",
    "Dictionaries": "menu_book",
    "Sets": "hub",
}

if "app_initialized" not in st.session_state:
    with st.spinner("🚀 Initializing PyPad — warming up the model…"):
        warm_up_model()
    st.session_state.app_initialized = True

if "selected_topic" not in st.session_state:
    st.session_state.selected_topic = None
if "lessons" not in st.session_state:
    st.session_state.lessons = {}

with st.sidebar:
    st.markdown("### :material/menu_book: Topics")
    st.caption("Pick one to start learning")
    for topic in TOPICS:
        is_selected = st.session_state.selected_topic == topic
        if st.button(
            topic,
            key=f"nav_{topic}",
            icon=f":material/{TOPIC_ICONS.get(topic, 'code')}:",
            type="primary" if is_selected else "secondary",
            width="stretch",
        ):
            st.session_state.selected_topic = topic
            st.rerun()

st.title(":material/school: PyPad Learn")
st.caption("Friendly, analogy-first Python lessons — powered by Ollama")

topic = st.session_state.selected_topic

if not topic:
    with st.container(border=True, horizontal_alignment="center"):
        st.markdown("### :material/waving_hand: Ready when you are")
        st.write("Choose a topic from the sidebar and I'll teach it to you like a friend would.")
else:
    header_col, action_col = st.columns([5, 1], vertical_alignment="center")
    with header_col:
        st.subheader(f":material/{TOPIC_ICONS.get(topic, 'code')}: {topic}")
    with action_col:
        if st.button("Regenerate", icon=":material/refresh:", width="stretch"):
            st.session_state.lessons.pop(topic, None)
            st.rerun()

    with st.chat_message("assistant", avatar=":material/school:"):
        if topic in st.session_state.lessons:
            st.markdown(st.session_state.lessons[topic])
        else:
            lesson_text = st.write_stream(stream_topic_lesson(topic))
            st.session_state.lessons[topic] = lesson_text
