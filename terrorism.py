# importing libraries
import streamlit as st 
import pandas as pd
import plotly.express as px



st.set_page_config(page_title="Incidents Dashbord", 
                   page_icon=None, layout="wide",
                    initial_sidebar_state='expanded')

# loading data
df= pd.read_excel('terro.xlsx')
df.head()

# sidebar
st.sidebar.header('Global Terrorism Index 2023')
st.sidebar.image('image.jpg')
st.sidebar.write('This Dashbord is using Global Index dataset from kaggle platform')
st.sidebar.write("")

st.sidebar.write("Filter your data:")
cat_filter =st.sidebar.selectbox("Categorical Filtring",[None,'Year','Country'])
num_filter =st.sidebar.selectbox("Numerical Filtring",[None,'Rank'])


#years = sorted(df["Year"].dropna().unique())
#selected_years = st.sidebar.multiselect(
   # "📅 Select Year",
   # options=years,
   # default=years
#)

st.sidebar.write("")
st.sidebar.markdown("Made with :relaxed: by Data analyst.[karim aka](https://www.youtube.com/@akarkabkarim)")

# body

# row a
#column
a1,a2,a3,a4,a5=st.columns(5)
average_score = df["Score"].mean()
a1.metric("📊 Avg Score", f"{average_score:.2f}")
a2.metric("📌Incidents",df['Incidents'].sum())
a3.metric("⚠️ Fatalities",df['Fatalities'].sum())
a4.metric("🏥 Injuries",df['Injuries'].sum())
a5.metric("👥 Hostages",df['Hostages'].sum())

# row b
st.subheader("Corr Fatalities vs Incidents")
fig=px.scatter(data_frame=df,x='Incidents',y='Fatalities'
               ,color=cat_filter,size=num_filter)
st.plotly_chart(fig,use_container_width=True)

st.subheader("Hostages by Year")
fig2= px.bar(data_frame=df,x='Year',y='Hostages')

# Force Plotly to show a tick mark for every single year
fig2.update_layout(
    xaxis = dict(
        tickmode = 'linear',
        tick0 = df['Year'].min(),
        dtick = 1 # Shows a tick every 1 year. Set to 2 for every other year.
    )
)

st.plotly_chart(fig2,use_container_width=False)

st.subheader("Incidents vs Fatalities")
fig_scatter = px.scatter(
        df,
        x="Incidents",
        y="Fatalities",
        size="Injuries",
        color="Score",
        hover_name="Country",
        size_max=50,
    )

st.plotly_chart(fig_scatter, use_container_width=True)

# row c
# c1,c2,c3=st.columns((4,3,3))

# with c1:
    
st.subheader("Incidents vs Years")
fig3=px.line(data_frame=df,x='Year',y='Incidents'
               ,color=cat_filter)

fig3.update_layout(
    xaxis = dict(
        tickmode = 'linear',
        tick0 = df['Year'].min(),
        dtick = 1 # Shows a tick every 1 year. Set to 2 for every other year.
    )
)
st.plotly_chart(fig3,use_container_width=True)
st.subheader("Global Index in Countries")
    
st.map(data=df,latitude='Latitude',longitude='Longitude',size=num_filter)

