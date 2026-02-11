import streamlit as st
import pandas as pd
st.title("Student Management Program")
st.write("Welcome")
st.subheader("Session-1: Add Students")
name1=st.text_input("Enter student name*",key="name1")
age1=st.number_input("Enter student age",min_value=1,key="age1")
dept1=st.text_input("Enter dept*",key="dept1")
adminno=st.text_input("Enter admission no*",key="adminno")
rollno=st.text_input("Enter rollno*",key="rollno")
if 'list_stud' not in st.session_state:
    st.session_state.list_stud=[]
if st.button("Add Student"):
    if name1!='' and dept1!='' and adminno!='':
        st.session_state.list_stud.append([name1, age1, dept1, adminno,rollno])
        st.success("Student added successfully!")
    else:
        st.warning("Please Enter The Details")    
if st.session_state.list_stud:
    df=pd.DataFrame(st.session_state.list_stud,columns=('Name','Age','Department','Admission No','Roll No'))
    st.table(df) 
else:
    st.info("NO STUDENTS INFO ADDED YET!!")       
st.subheader("Session-2: Remove students")
name2=st.text_input("Enter name of the student to be removed",key="name2")
dept2=st.text_input("Enter dept of the student to be removed",key="dept2")
admino2=st.text_input("Enter admin no of the student to be removed",key="admino2")
rollno2=st.text_input("Enter roll no to remove data",key='rollno2')
if st.button("Remove student"):
    found = False
    for student in st.session_state.list_stud:
        if student[0] == name2 and student[2] == dept2 and student[3] == admino2 or student[4]==rollno2:
            st.session_state.list_stud.remove(student)
            st.success("Student details removed successfully!")
            found = True
            break

    if not found:
        st.warning("Student not found in the list.")
if st.session_state.list_stud:
    df=pd.DataFrame(st.session_state.list_stud,columns=('Name','Age','Department','Admission No','Roll No'))
    st.table(df)      
else:
    st.info("NO STUDENTS TO REMOVE")    