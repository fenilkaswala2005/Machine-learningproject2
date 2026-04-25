import  streamlit as st   
import pickle
import pandas as pd
import os


logo_paths = {
    'Mumbai Indians': 'images/Mumbai Indians.png',
    'Chennai Super Kings': 'images/Chennai Super Kings.png',
    'Royal Challengers Bangalore': 'images/Royal Challengers Bangalore.png',
    'Kolkata Knight Riders': 'images/Kolkata Knight Riders.png',
    'Rajasthan Royals': 'images/Rajasthan Royals.png',
    'Delhi Capitals': 'images/Delhi Capitals.png',
    'Sunrisers Hyderabad': 'images/Sunrisers Hyderabad.png',
    'Kings XI Punjab': 'images/Kings XI Punjab.png'
}
teams=['Sunrisers Hyderabad',
 'Mumbai Indians',
 'Royal Challengers Bangalore',
 'Kolkata Knight Riders',
 'Kings XI Punjab',
 'Chennai Super Kings',
 'Rajasthan Royals',
 'Delhi Capitals']

cities=['Hyderabad', 'Bangalore', 'Mumbai', 'Indore', 'Kolkata', 'Delhi',
       'Chandigarh', 'Jaipur', 'Chennai', 'Cape Town', 'Port Elizabeth',
       'Durban', 'Centurion', 'East London', 'Johannesburg', 'Kimberley',
       'Bloemfontein', 'Ahmedabad', 'Cuttack', 'Nagpur', 'Dharamsala',
       'Visakhapatnam', 'Pune', 'Raipur', 'Ranchi', 'Abu Dhabi',
       'Sharjah', 'Mohali', 'Bengaluru']
pipe = pickle.load(open(r"C:\Users\Dell\PyCharmMiscProject\mypython\streamlit\pipe.pkl", "rb"))


st.title("IPL WIN PREDICTOR")


col1, col2 = st.columns(2)

with col1:
    batting_team = st.selectbox("Select the batting team", sorted(teams))
    
    if batting_team in logo_paths:
        st.image(logo_paths[batting_team], width=150)

with col2:
    bowling_team = st.selectbox("Select the bowling team", sorted(teams))
    
    if bowling_team in logo_paths:
        st.image(logo_paths[bowling_team], width=150)
    
if batting_team==bowling_team:
    st.write(f"Select the Different team")    
    
selected_city=st.selectbox("Select the host city",sorted(cities))    
        # cd "c:\Users\Dell\PyCharmMiscProject\mypython\streamlit"
        
        
target = st.number_input('Target', min_value=0,max_value=300, step=1, format="%d")

col3, col4, col5 = st.columns(3)

with col3:        
    score = st.number_input('Score', min_value=0, max_value=target+1,step=1, format="%d")
    
with col4:
    overs = st.number_input('Over completed', min_value=0.0, max_value=20.0, step=0.1)
    
with col5:
    wicket = st.number_input("Wickets out", min_value=0, max_value=10, step=1, format="%d")
 
    
    
if st.button("Predict the probability"):
    target = int(target)
    score = int(score)
    wicket = int(wicket)

    runs_left = target - score

    overs_completed = int(overs)
    balls_in_current_over = int((overs - overs_completed) * 10)

    balls_bowled = (overs_completed * 6) + balls_in_current_over
    balls_left = 120 - balls_bowled

    wickets = 10 - wicket
    crr = score / (balls_bowled / 6)
    rrr = (runs_left * 6) / balls_left

    
    input_df=pd.DataFrame({'batting_team':[batting_team],'bowling_team':[bowling_team],'city':[selected_city],'runs_left':[runs_left],'balls_left':[balls_left],'wickets':[wickets],'total_runs_x':[target],'crr':[crr],'rrr':[rrr]})      
    st.table(input_df)
    result=pipe.predict_proba(input_df)
    loss = result[0][0]
    win = result[0][1]
    st.header(batting_team + "- " + str(round(win*100)) + "%")
    st.header(bowling_team + "- " + str(round(loss*100)) + "%")