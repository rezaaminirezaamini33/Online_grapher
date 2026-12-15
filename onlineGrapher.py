import streamlit as st
import pandas as pd
from matplotlib import pyplot as plt

st.title("CSV Analyzer")
st.write("developed by Reza Amini")
con1 = st.container()
upload = con1.file_uploader(label="Upload CSV file")
s1 = st.session_state
if "plot_type" not in s1:
    s1.plot_type = None
if upload:
    name = upload.name
    name = name[:name.find(".csv")]
    data = pd.read_csv(upload)
    con1.dataframe(data=data)
    group = con1.selectbox(label="Target group",options=data.keys().values)
    groups = []
    for key in data.keys():
        if data[key].dtype == "int64" or data[key].dtype == "float64" and key != group:
            groups.append(key)
    #groups.remove(group)
    target_col = con1.selectbox(label="Column to analyze",options=groups)
    gr = None
    s1.plot_type = con1.selectbox(label="Chart Type",options=["Line","Bar","Scatter shot"])
    grids = con1.checkbox(label="Grid lines")
    commit = con1.button(label="Accept/Draw")
    if commit:
        gr = data.groupby(group)

    sel = con1.selectbox(label="select function",options=["Avrage","Max","Min","Sum","Count"])
    if gr:
    #aggreged =  gr[target_col].mean()
        if sel == "Avrage":
            aggreged = gr[target_col].mean()
        elif sel == "Max":
            aggreged = gr[target_col].max()
        elif sel == "Min":
            aggreged = gr[target_col].min()
        elif sel == "Sum":
            aggreged = gr[target_col].sum()
        elif sel == "Count":
            aggreged = gr[target_col].count()

        con2 = st.container()
        aggframe = aggreged.to_frame().reset_index()
        f2 = con1.dataframe(data=aggframe)
        fig = plt.figure(figsize=(12, 8))
        if s1.plot_type == "Line":
            plt.plot(aggframe[group], aggframe[target_col])
        elif s1.plot_type == "Bar":
            plt.bar(aggframe[group], aggframe[target_col])
        elif s1.plot_type == "Scatter shot":
            plt.scatter(aggframe[group], aggframe[target_col],s=20)
        plt.title(label=name,fontsize=30)
        plt.xlabel(f"{group}", fontsize=20)
        plt.ylabel(f"{sel} {target_col}", fontsize=20)
        plt.xticks(rotation=90, fontsize=15)
        plt.grid(visible=grids)
        plt.tight_layout()
        plt = st.pyplot(fig=fig)
