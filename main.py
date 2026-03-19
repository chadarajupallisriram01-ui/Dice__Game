import os 
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__),"..")))

import streamlit as st
import random as r
from PIL import Image
import time

st.markdown("""<h2 style='color:orange;font-size:14'>Game Instructions </h2><p><b>
            1. if Dice number is 1 your Present Score will be Zero(0)<br> 2. If you want to Pass the Chance use Hold </b></p>""",unsafe_allow_html=True)


if "target" not in st.session_state:
    st.session_state.target = 222

if "p1" not in st.session_state:
    st.session_state.p1 = 0

if "p2" not in st.session_state:
    st.session_state.p2 = 0

if "Player" not in st.session_state:
    st.session_state.Player = 1

if "game_over" not in st.session_state:
    st.session_state.game_over = False

if "action" not in st.session_state:
    st.session_state.action = False

if "image" not in st.session_state:
    st.session_state.image = 0

if "image1" not in  st.session_state:
    st.session_state.image1 = 0


st.title("Dice Roller by Developer SriRam..")

st.subheader(f"Your Target : {st.session_state.target}")


def Person_1():
    n=r.randint(1,6)
    st.session_state.image = n
    if n>1:
        st.session_state.p1 +=n
    if st.session_state.p1 >= st.session_state.target:
        st.session_state.p1 = st.session_state.target
        st.set_page_config(layout="centered")
        st.success("Player_1 you Won the Match..")
        st.session_state.game_over=True
        st.balloons()
    if n==1:
        st.session_state.p1 *=0
    st.session_state.image = n

def Person_2():
    n=r.randint(1,6)
    st.session_state.image1 = n
    if n>1:
        st.session_state.p2 +=n
    if st.session_state.p2 >= st.session_state.target:
        st.session_state.p2 = st.session_state.target
        st.set_page_config(layout="centered")
        st.success("Player_2 you Won the Match..")
        st.session_state.game_over = True
        st.balloons()
    if n==1:
        st.session_state.p2 *=0
    
    
col1, col2, col3, col4 = st.columns(4)



with col1:
    if st.button("🎲 Roll P1",disabled=(st.session_state.Player !=1 or st.session_state.game_over)):
        st.session_state.Player = 1
        st.session_state.action =True
        st.rerun()

with col2:
    if st.button("🤚 Hold P1",disabled=(st.session_state.Player !=1 or st.session_state.game_over)):
        if st.session_state.Player == 1:
            st.session_state.Player = 2
            st.session_state.action = False
        st.rerun()


with col3:
    if st.button("🤚 Hold P2",disabled=(st.session_state.Player !=2 or st.session_state.game_over)):
        if st.session_state.Player == 2:
            st.session_state.Player = 1
            st.session_state.action = False
        st.rerun()

with col4:
    if st.button("🎲 Roll P2",disabled=(st.session_state.Player !=2 or st.session_state.game_over)):
        st.session_state.Player = 2
        st.session_state.action =True
        st.rerun()


if st.session_state.Player == 1:
    if st.session_state.action == True:
        Person_1()
elif st.session_state.Player == 2:
    if st.session_state.action ==True:
        Person_2()

col1,col2 = st.columns(2)

with col1:
    if st.session_state.image == 1:
        img = Image.open("dice_1.png")
        st.image(img, caption="Dice 1",width=250)
    if st.session_state.image ==2:
        img1 = Image.open("dice_2.png")
        st.image(img1, caption="Dice 2",width=250)
    if st.session_state.image ==3:
        img1 = Image.open("dice_3.png")
        st.image(img1, caption="Dice 3",width=250)
    if st.session_state.image ==4:
        img1 = Image.open("dice_4.png")
        st.image(img1, caption="Dice 4",width=250)
    if st.session_state.image ==5:
        img1 = Image.open("dice_5.png")
        st.image(img1, caption="Dice 5",width=250)
    if st.session_state.image ==6:
        img1 = Image.open("dice_6.png")
        st.image(img1, caption="Dice 6",width=250)
    
        
with col2:
    if st.session_state.image1 ==1:
        img1 = Image.open("dice_1.png")
        st.image(img1, caption="Dice 1",width=250)
    if st.session_state.image1 ==2:
        img1 = Image.open("dice_2.png")
        st.image(img1, caption="Dice 2",width=250)
    if st.session_state.image1 ==3:
        img1 = Image.open("dice_3.png")
        st.image(img1, caption="Dice 3",width=250)
    if st.session_state.image1 ==4:
        img1 = Image.open("dice_4.png")
        st.image(img1, caption="Dice 4",width=250)
    if st.session_state.image1 ==5:
        img1 = Image.open("dice_5.png")
        st.image(img1, caption="Dice 5",width=250)
    if st.session_state.image1 ==6:
        img1 = Image.open("dice_6.png")
        st.image(img1, caption="Dice 6",width=250)

col1, col2 = st.columns(2)

with col1:
    st.number_input("Player 1 Score",value = st.session_state.p1, disabled=True)

with col2:
    st.number_input("Player 2 Score",value =st.session_state.p2, disabled=True)

