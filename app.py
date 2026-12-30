import streamlit as st
import pandas as pd, random, sqlite3
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

st.set_page_config(page_title="Hyderabad Digital Twin AI", page_icon="🏙️", layout="wide")

st.markdown("""<style>
.stApp{background:linear-gradient(-45deg,#000428,#2b0057,#004e92,#ff00e5,#00c6ff,#001233);
background-size:400% 400%;animation:glow 10s ease infinite;color:white}
@keyframes glow{0%{background-position:0% 50%}50%{background-position:100% 50%}100%{background-position:0% 50%}}
h1{color:white!important;text-shadow:0 0 10px #00e5ff,0 0 30px #00e5ff,0 0 50px #ff00e5}
h2,h3{color:#aefcff!important;text-shadow:0 0 14px #00e5ff}
p,label{color:white!important}
.card{background:rgba(0,0,0,.35);backdrop-filter:blur(10px);padding:22px;border-radius:22px;
text-align:center;border:1px solid #00e5ff;box-shadow:0 0 22px rgba(0,229,255,.9)}
.big{font-size:30px;font-weight:bold;color:#ffe600;text-shadow:0 0 16px #ffea00}
.stButton>button{background:linear-gradient(90deg,#ff00e5,#00c6ff);color:white!important;
border:none;border-radius:14px;font-weight:bold;box-shadow:0 0 20px rgba(255,0,229,.9)}
section[data-testid="stSidebar"]{background:linear-gradient(180deg,#1a0033,#001233);
box-shadow:5px 0 30px rgba(0,229,255,.7)}
div[data-baseweb="select"]>div,div[data-baseweb="input"]>div{background:white!important;border-radius:12px!important}
div[data-baseweb="select"] *,div[data-baseweb="input"] *,input,textarea{color:black!important}
div[data-testid="stAlert"],div[data-testid="stAlert"] *{background:white!important;color:black!important}
div[data-testid="stChatMessage"],div[data-testid="stChatMessage"] *{background:white!important;color:black!important}
ul[role="listbox"]{background:white!important}ul[role="listbox"] li{color:black!important}
</style>""", unsafe_allow_html=True)

def db(): return sqlite3.connect("city.db")
def init():
    c=db()
    c.execute("CREATE TABLE IF NOT EXISTS alerts(id INTEGER PRIMARY KEY AUTOINCREMENT,time TEXT,area TEXT,alert TEXT,level TEXT)")
    c.execute("CREATE TABLE IF NOT EXISTS complaints(id INTEGER PRIMARY KEY AUTOINCREMENT,time TEXT,name TEXT,area TEXT,problem TEXT,status TEXT)")
    c.commit();c.close()
def save_alert(a,al,l):
    c=db();c.execute("INSERT INTO alerts(time,area,alert,level) VALUES(?,?,?,?)",
    (datetime.now().strftime("%Y-%m-%d %H:%M"),a,al,l));c.commit();c.close()
def get_table(t):
    c=db();d=pd.read_sql(f"SELECT * FROM {t} ORDER BY id DESC",c);c.close();return d

init()
areas=[("Hitech City",17.4435,78.3772),("Charminar",17.3616,78.4747),("Secunderabad",17.4399,78.4983),
("Kukatpally",17.4849,78.4138),("LB Nagar",17.3457,78.5522),("Banjara Hills",17.4156,78.4347),
("Uppal",17.3984,78.5583),("Airport",17.2403,78.4294)]
random.seed(datetime.now().minute);data=[]
for name,lat,lon in areas:
    traffic,crowd,rain=random.randint(25,96),random.randint(20,95),random.randint(0,80)
    data.append({"area":name,"lat":lat,"lon":lon,"traffic":traffic,"crowd":crowd,"rain":rain,
    "aqi":random.randint(55,210),"temp":random.randint(31,44),"flood":min(100,rain+random.randint(0,25)),
    "metro":random.randint(20,95),"parking":random.randint(5,90),"hospital":random.randint(5,25),
    "ev":random.randint(2,30),"waste":random.randint(30,98),"water":random.randint(40,100),
    "noise":random.randint(45,95),"safety":random.randint(55,98)})
df=pd.DataFrame(data)
def status(v): return "Danger" if v>80 else "Warning" if v>55 else "Safe"
def row(area): return df[df.area==area].iloc[0]

st.title("Hyderabad Digital Twin AI 2030")
st.write(f"### Live City Brain - {datetime.now().strftime('%d %b %Y, %I:%M %p')}")
menu=st.sidebar.radio("Menu",["Dashboard","Live Map","Traffic AI","Rain Flood","Metro Parking",
"Smart Route","Future Prediction","Ask City AI","Voice City AI","Emergency SOS",
"Weather Environment","Hospital EV Water","Safety Ranking","Events Tourism",
"Citizen Complaint","CCTV Live","AI Traffic Police","School Office Rush",
"Delivery Rider","Street Lights Lake","Carbon Blood Bank","Compare Areas",
"My Favorite Area","City Quiz","Analytics Database"])

if menu=="Dashboard":
    score=int(100-df.traffic.mean()*.4-df.aqi.mean()*.15-df.rain.mean()*.2)
    pulse=int(60+df.traffic.mean()*.6)
    mood="Happy City" if score>70 else "Normal City" if score>50 else "Stressed City"
    danger=df.loc[df.traffic.idxmax()];best=df.loc[df.safety.idxmax()]
    st.markdown("""<div style="background:linear-gradient(90deg,#ff00e5,#6a00f4,#00c6ff);padding:26px;
    border-radius:24px;text-align:center;box-shadow:0 0 45px #00e5ff">
    <div style="font-size:36px;font-weight:bold;color:white">HYDERABAD CITY BRAIN</div>
    <div style="font-size:20px;color:white">City ki heartbeat undi, mood undi, future kuda undi!</div>
    </div>""",unsafe_allow_html=True);st.write("")
    cols=st.columns(4)
    for col,val,label in zip(cols,[f"{pulse} BPM",mood,f"{score}/100",best.area],
    ["City Pulse","City Mood","Health Score","Safest Area"]):
        col.markdown(f"<div class='card'><div class='big'>{val}</div>{label}</div>",unsafe_allow_html=True)
    c1,c2=st.columns(2)
    fig=go.Figure(go.Indicator(mode="gauge+number",value=score,title={"text":"City Health"},
    gauge={"axis":{"range":[0,100]},"bar":{"color":"#00e5ff"},
    "steps":[{"range":[0,50],"color":"red"},{"range":[50,75],"color":"orange"},{"range":[75,100],"color":"green"}]}))
    fig.update_layout(paper_bgcolor="rgba(0,0,0,0)",font={"color":"white"},height=320)
    c1.plotly_chart(fig,use_container_width=True)
    radar=go.Figure(go.Scatterpolar(r=[df.traffic.mean(),df.rain.mean(),df.crowd.mean(),df.aqi.mean()/2,df.safety.mean(),df.metro.mean()],
    theta=["Traffic","Rain","Crowd","AQI","Safety","Metro"],fill="toself",line_color="#ff00e5"))
    radar.update_layout(polar={"radialaxis":{"range":[0,100]}},paper_bgcolor="rgba(0,0,0,0)",font={"color":"white"},height=320,title="City Radar")
    c2.plotly_chart(radar,use_container_width=True)
    st.subheader("Time Machine - Future Hyderabad")
    hours=st.slider("Enni hours future?",0,6,2)
    c1,c2,c3=st.columns(3)
    c1.metric("Traffic Future",f"{min(100,int(df.traffic.mean()+hours*9))}%")
    c2.metric("Rain Future",f"{min(100,int(df.rain.mean()+hours*7))}%")
    c3.metric("AI Advice","Metro Use Cheyyi" if df.traffic.mean()+hours*9>75 else "Car Okay")
    st.subheader("What-If AI")
    c1,c2,c3=st.columns(3)
    if c1.button("Heavy Rain Vasthe?"): st.error("Flood 85% | Traffic 92% | LB Nagar danger!")
    if c2.button("Cricket Match Unte?"): st.warning("Uppal crowd 98% | Traffic 90%!")
    if c3.button("Festival Ayithe?"): st.info("Charminar crowd 96% | Metro best!")
    st.info(f"City AI: Naa pulse {pulse} BPM, nenu {mood}. {danger.area} jam ekkuva, {best.area} safe.")
    st.subheader("Area Live Cards")
    for i in range(0,len(df),4):
        cols=st.columns(4)
        for col,(_,r) in zip(cols,df.iloc[i:i+4].iterrows()):
            color="#00ff88" if r.traffic<55 else "#ffea00" if r.traffic<80 else "#ff3355"
            col.markdown(f"""<div style="background:rgba(0,0,0,.5);padding:18px;border-radius:18px;text-align:center;
            border:2px solid {color};box-shadow:0 0 20px {color};margin-bottom:14px">
            <div style="font-size:19px;font-weight:bold;color:white">{r.area}</div>
            <div style="font-size:30px;font-weight:bold;color:{color}">{r.traffic}%</div>
            <div style="color:white">Traffic<br>Crowd {r.crowd}%<br>Rain {r.rain}%<br>Safety {r.safety}</div></div>""",unsafe_allow_html=True)

elif menu=="Live Map":
    st.map(df[["lat","lon"]]);area=st.selectbox("Area",df.area);r=row(area)
    st.info(f"{area} {status(r.traffic)} | Traffic {r.traffic}% | Crowd {r.crowd}% | AQI {r.aqi} | Safety {r.safety}/100")

elif menu=="Traffic AI":
    hour=st.slider("Time Hour",0,23,19)
    for _,r in df.iterrows():
        f=min(100,int(r.traffic+(25 if hour in [8,9,18,19,20] else -12)))
        st.write(f"**{r.area}** Traffic **{f}%** {status(f)} | Signal {'90 sec' if f>75 else '45 sec' if f>50 else '20 sec'}");st.progress(f/100)

elif menu=="Rain Flood":
    rain=st.slider("Rainfall mm",0,150,60)
    for _,r in df.iterrows():
        flood=min(100,int(rain*.7+random.randint(0,20)))
        st.write(f"**{r.area}** Flood {flood}% {status(flood)} | Temp {r.temp}C");st.progress(flood/100)

elif menu=="Metro Parking":
    for _,r in df.iterrows(): st.write(f"**{r.area}** Metro {r.metro}% | Crowd {r.crowd}% | Parking {r.parking} slots")
    st.plotly_chart(px.bar(df,x="area",y="metro",color="metro",title="Metro Crowd"),use_container_width=True)

elif menu=="Smart Route":
    frm=st.selectbox("From",df.area);to=st.selectbox("To",df.area,index=2)
    if st.button("Best Route Cheppu"):
        t=int(row(to).traffic);car=int(25+t*.6);metro=int(30+t*.15)
        st.success(f"Car {car} mins | Metro {metro} mins | Traffic {t}%")
        st.info("Metro best!" if metro<car else "Car/Bike best!")

elif menu=="Future Prediction":
    pred=pd.DataFrame({"time":["Now","+1h","+2h","+3h","+6h"],
    "traffic":[int(df.traffic.mean()+x) for x in [0,12,20,8,-15]],
    "rain":[int(df.rain.mean()+x) for x in [0,10,25,15,-5]],
    "crowd":[int(df.crowd.mean()+x) for x in [0,8,15,5,-10]]})
    st.plotly_chart(px.line(pred,x="time",y=["traffic","rain","crowd"],markers=True,title="Next 6 Hours"),use_container_width=True)

elif menu=="Ask City AI":
    if "chat" not in st.session_state: st.session_state.chat=[]
    for role,msg in st.session_state.chat:
        with st.chat_message(role): st.write(msg)
    q=st.chat_input("Adugu: Hitech City traffic ela undi?")
    if q:
        st.session_state.chat.append(("user",q));ans="Area peru cheppu, example Hitech City"
        for _,r in df.iterrows():
            if r.area.lower().split()[0] in q.lower():
                ans=f"{r.area}: Traffic {r.traffic}%, Crowd {r.crowd}%, Rain {r.rain}%, Safety {r.safety}/100.";break
        st.session_state.chat.append(("assistant",ans));st.rerun()

elif menu=="Voice City AI":
    lang=st.selectbox("Language",["Telugu","English","Hindi"])
    audio=st.audio_input("Mic click chesi matladu")
    if audio: st.audio(audio);st.success("Voice vinnanu!")
    area=st.selectbox("Area",df.area);r=row(area)
    msg=f"{area} traffic {r.traffic} percent. Metro use cheyyi." if lang=="Telugu" else f"Traffic in {area} is {r.traffic} percent. Use metro."
    st.info(msg)

elif menu=="Emergency SOS":
    area=st.selectbox("Emergency Area",df.area);c1,c2=st.columns(2)
    if c1.button("Ambulance Route"):
        save_alert(area,"Ambulance Green Corridor","High");st.success(f"{area} green corridor ready. ETA 12 mins.")
    if c2.button("SOS Send Cheyyi"):
        save_alert(area,"SOS Emergency","Critical");st.error(f"SOS sent from {area}!");st.balloons()

elif menu=="Weather Environment":
    for _,r in df.iterrows(): st.write(f"**{r.area}** Temp {r.temp}C | Rain {r.rain}% | AQI {r.aqi} | Noise {r.noise} dB")

elif menu=="Hospital EV Water":
    for _,r in df.iterrows(): st.write(f"**{r.area}** Hospital {r.hospital} mins | EV {r.ev} | Waste {r.waste}% | Water {r.water}%")

elif menu=="Safety Ranking":
    rank=df.sort_values("safety",ascending=False)
    for i,(_,r) in enumerate(rank.iterrows(),1): st.write(f"**{i}. {r.area}** Safety {r.safety}/100")
    st.plotly_chart(px.bar(rank,x="area",y="safety",color="safety",title="Safety"),use_container_width=True)

elif menu=="Events Tourism":
    st.info("Charminar Heritage Walk - Evening best");st.info("Golconda Light Show 7 PM");st.info("Hussain Sagar Boating Open")

elif menu=="Citizen Complaint":
    name=st.text_input("Nee Peru");area=st.selectbox("Area",df.area)
    problem=st.selectbox("Problem",["Road Damage","Water Problem","Garbage","Street Light","Traffic"])
    if st.button("Submit Cheyyi") and name:
        c=db();c.execute("INSERT INTO complaints(time,name,area,problem,status) VALUES(?,?,?,?,?)",
        (datetime.now().strftime("%Y-%m-%d %H:%M"),name,area,problem,"Pending"));c.commit();c.close()
        st.success("Complaint submit ayyindi!");st.balloons()
    st.dataframe(get_table("complaints"),use_container_width=True)

elif menu=="CCTV Live":
    area=st.selectbox("Camera Area",df.area);r=row(area)
    st.error(f"LIVE CAM {area} | {datetime.now().strftime('%I:%M:%S %p')}")
    st.info(f"Vehicles {r.traffic*12} | People {r.crowd*20} | Traffic {r.traffic}%");st.progress(r.traffic/100)

elif menu=="AI Traffic Police":
    for _,r in df.iterrows():
        st.write(f"**{r.area}** {r.traffic}% - {'Divert cheyyi' if r.traffic>85 else 'Signal penchu' if r.traffic>60 else 'Normal'}")

elif menu=="School Office Rush":
    time=st.selectbox("Time",["7 AM School","9 AM Office","4 PM Return","7 PM Return"])
    rush={"7 AM School":70,"9 AM Office":92,"4 PM Return":78,"7 PM Return":95}[time]
    st.metric(time,f"{rush}% Rush");st.progress(rush/100)

elif menu=="Delivery Rider":
    area=st.selectbox("Delivery Area",df.area);r=row(area)
    st.success(f"{area} delivery {int(15+r.traffic*.4)} mins | Traffic {r.traffic}%")

elif menu=="Street Lights Lake":
    for _,r in df.iterrows():
        st.write(f"**{r.area}** Lights {random.randint(70,100)}% ON | Lake {min(100,r.rain+30)}%")

elif menu=="Carbon Blood Bank":
    vehicle=st.selectbox("Vehicle",["Car","Bike","Metro","Bus","Cycle"])
    st.metric("CO2 per Trip",f"{ {'Car':180,'Bike':90,'Metro':25,'Bus':40,'Cycle':0}[vehicle] } grams")
    st.write("Blood: O+ Available | A+ Available | B- Low | AB+ Available")

elif menu=="Compare Areas":
    c1,c2=st.columns(2);a1=c1.selectbox("Area 1",df.area);a2=c2.selectbox("Area 2",df.area,index=1)
    r1,r2=row(a1),row(a2)
    st.dataframe(pd.DataFrame({"Feature":["Traffic","Crowd","Rain","AQI","Safety"],a1:[r1.traffic,r1.crowd,r1.rain,r1.aqi,r1.safety],a2:[r2.traffic,r2.crowd,r2.rain,r2.aqi,r2.safety]}),use_container_width=True)
    st.success(f"Winner: {a1 if r1.safety-r1.traffic>r2.safety-r2.traffic else a2}")

elif menu=="My Favorite Area":
    fav=st.selectbox("Favorite Area",df.area)
    if st.button("Save Favorite"): st.session_state.fav=fav;st.success("Save ayyindi!");st.balloons()
    if "fav" in st.session_state:
        r=row(st.session_state.fav);st.info(f"{r.area}: Traffic {r.traffic}% | Safety {r.safety}/100")

elif menu=="City Quiz":
    q=st.radio("Charminar eppudu kattaru?",["1591","1600","1700","1800"])
    if st.button("Check Cheyyi"):
        st.success("Correct!") if q=="1591" else st.error("Wrong, answer 1591")

elif menu=="Analytics Database":
    st.plotly_chart(px.pie(df,names="area",values="traffic",title="Traffic Share"),use_container_width=True)
    st.dataframe(get_table("alerts"),use_container_width=True)
    st.download_button("Daily Report CSV",df.to_csv(index=False),"hyderabad_report.csv")