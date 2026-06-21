import io
import traceback
from contextlib import redirect_stdout

import streamlit as st

from ollamacall import debug_python_error

st.set_page_config(page_title="PyPad", page_icon="🐍", layout="wide")
st.title("🐍 play with PyPad")
st.caption("Learn Python Interactively")

TOPICS = {
    "Variables": {
        "description": "Variables store values so your program can use them again and again.",
        "lesson": "In Python, a variable is a name that refers to a value. Use variables to keep data such as text, numbers, and more. Variables make code easier to read and reuse.",
        "code": '''name = "Sudha"
age = 30
print("Name:", name)
print("Age:", age)
''',
    },
    "Data Types": {
        "description": "Python supports multiple data types for different kinds of information.",
        "lesson": "Every value in Python belongs to a type, like text, whole numbers, decimals, or true/false values. Knowing data types helps you pick the right operations and avoid errors.",
        "code": '''name = "Python"
year = 2026
price = 99.99
active = True
print(type(name), "->", name)
print(type(year), "->", year)
print(type(price), "->", price)
print(type(active), "->", active)
''',
    },
    "Operators": {
        "description": "Operators let you calculate, compare, and combine values.",
        "lesson": "Operators are the symbols Python uses to do math and comparisons. They help you add, subtract, compare values, and create logic in your programs.",
        "code": '''a = 10
b = 5
print("Add:", a + b)
print("Subtract:", a - b)
print("Multiply:", a * b)
print("Divide:", a / b)
print("Is a bigger than b?", a > b)
''',
    },
    "If Else": {
        "description": "Use conditions to make decisions in your code.",
        "lesson": "`if` statements allow your program to choose what to do based on conditions. The `else` block runs only when the `if` condition is false.",
        "code": '''age = 20
if age >= 18:
    print("Adult")
else:
    print("Minor")
''',
    },
    "Loops": {
        "description": "Loops repeat actions until a task is complete.",
        "lesson": "Loops are useful when you want to run the same code multiple times. A `for` loop steps through values like numbers or list items.",
        "code": '''for i in range(5):
    print("Count:", i)
''',
    },
    "Functions": {
        "description": "Functions package reusable behavior in one place.",
        "lesson": "Functions let you define a block of code once and call it later. They keep your program organized and reduce repetition.",
        "code": '''def greet(name):
    return f"Hello {name}!"

message = greet("Sudha")
print(message)
''',
    },
    "Lists": {
        "description": "Lists store ordered sequences of items.",
        "lesson": "Lists hold multiple values in order. You can access items by index, loop through them, and change the list as needed.",
        "code": '''fruits = ["Apple", "Banana", "Orange"]
print("First fruit:", fruits[0])
for fruit in fruits:
    print("Fruit:", fruit)
''',
    },
    "Tuples": {
        "description": "Tuples are like lists but cannot be changed.",
        "lesson": "Use tuples when you need an ordered collection that should stay the same. Tuples are often used for fixed groups of values.",
        "code": '''colors = ("Red", "Blue", "Green")
print("First color:", colors[0])
print("Tuple length:", len(colors))
''',
    },
    "Dictionaries": {
        "description": "Dictionaries store values using keys.",
        "lesson": "A dictionary maps keys to values. It is ideal for data where each value has a name, like a student record or settings.",
        "code": '''student = {
    "name": "John",
    "marks": 90,
    "grade": "A",
}
print("Student name:", student["name"])
print("Marks:", student["marks"])
''',
    },
    "Sets": {
        "description": "Sets hold unique items without a specific order.",
        "lesson": "Sets are useful when you only care about whether something exists or when duplicates should be removed automatically.",
        "code": '''numbers = {1, 2, 3, 4, 4, 5}
print("Unique numbers:", numbers)
print("Contains 3?", 3 in numbers)
''',
    },
}

broken_code = '''for i in range(5)
    print(i)
'''

if "latest_code" not in st.session_state:
    st.session_state["latest_code"] = ""

if "latest_error" not in st.session_state:
    st.session_state["latest_error"] = ""

tabs = st.tabs(list(TOPICS.keys()))
for tab, topic_name in zip(tabs, TOPICS.keys()):
    with tab:
        topic = TOPICS[topic_name]
        st.subheader(topic_name)
        st.write(topic["description"])
        st.info(topic.get("lesson", ""))
        st.markdown("### Sample Code")
        code = st.text_area(
            "Edit and Run",
            value=topic["code"],
            height=250,
            key=f"code_{topic_name}",
        )

        if st.button(f"▶ Run Code - {topic_name}", key=f"run_{topic_name}"):
            output_buffer = io.StringIO()
            try:
                with redirect_stdout(output_buffer):
                    exec(code, {})
                output = output_buffer.getvalue()
                st.success("Executed Successfully")
                st.code(output or "(No output)")
            except Exception:
                error_text = traceback.format_exc()
                st.error("Execution Failed")
                st.code(error_text)
                st.session_state["latest_code"] = code
                st.session_state["latest_error"] = error_text

st.divider()
st.header("🛠 Debug Assistant (Ollama)")
st.write(
    "Generate an error intentionally, run the code, then click Fix Error. "
    "Use the broken example button below to demonstrate syntax debugging."
)

col1, col2 = st.columns([2, 1])
with col1:
    error_box = st.text_area(
        "Paste Error Here",
        value=st.session_state.get("latest_error", ""),
        height=200,
        key="error_box",
    )
with col2:
    st.write("### Quick Demo")
    if st.button("Load Broken Example"):
        st.session_state["latest_code"] = broken_code
        st.session_state["latest_error"] = "SyntaxError: expected ':'\n"
        st.success("Broken example loaded.")

if st.button("Fix Error using Ollama"):
    code = st.session_state.get("latest_code", "")
    if not error_box:
        st.warning("No error provided.")
    else:
        with st.spinner("Analyzing..."):
            result = debug_python_error(code, error_box)
        st.markdown(result)
