import streamlit as rs
col1,col2=rs.columns([1,5])
with col1:
    rs.image("C:\\Users\\sagar\\Pictures\\inno.png",width=100)
with col2:
    rs.title(" Innomatics Research Labs")
rs.header("student login")
name=rs.text_input("enter your name")
rs.selectbox("Choose your Course",["Data Analist","Data Science","Full Stack Developer"])
password=rs.number_input("password")
if rs.button("login"):
    rs.toast("welcome back..")
    if name=='sagar':
        if password==1234:
            rs.success("login successfully")
            rs.balloons()
        else:
            rs.warning("incorrect password")
    else:
        rs.error("invalid name")


        