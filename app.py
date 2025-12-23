import streamlit as st

st.set_page_config(page_title="Basic calculator",layout="centered")
st.title("SIMPLE CALCULATOR")
st.write("A basic calculator using streamlit")
n1=st.number_input("enter value:",key="num1")
n2=st.number_input("enter value:",key="num2")
operation=st.selectbox("select operation",("addition","subtraction","multiplication","division"))
if operation == "addition":
    result=n1+n2
if operation == "subtraction":
    result=n1-n2
if operation == "multiplication":
    result=n1*n2
if operation == "division":
    result=n1/n2
st.write("number1:",n1,"number2:",n2)
st.write("result:",result)