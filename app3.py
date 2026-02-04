import streamlit as st 

st.title("basic calculator")

num1 = st.number_input("enter the number")
num2 = st.number_input("enter second number")

operation = st.selectbox("select operation:",["add","subtract","multiply","divide"])

if st.button("calculate"):
    if operation == "Add":
       result = num1 + num2
    elif operation == "subtract":
       result = num1 - num2 
    elif operation == "multiply":
       result = num1 * num2 
    elif operation == "divide":
        result = num1 / num2 
        if num2 !=0:
            result = num1 / num2
        else:
           result = "Error: division by zero"
    st.write("the result of(operation)ing{num1} and {num2} is: {result}")      
