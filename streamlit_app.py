import streamlit as st
import pandas as pd
import plotly.express as px
import numpy as np

st.title("TSN Echo Analysis ⭐⭐⭐")

st.markdown(
    "This website was built specifically for Echo Analalysis, please do not upload other files!"
)

std_file = st.file_uploader("Upload Vevo .csv STD file", type=["csv"], accept_multiple_files=True)
rev_file = st.file_uploader("Upload Vevo .csv REV file", type=["csv"], accept_multiple_files=True)

start_analysis = st.button("Start Analysis")

if start_analysis:
    if not std_file and not rev_file:
        st.warning("Please upload both files to continue.")
    elif not std_file:
        st.warning("Please upload Vevo .csv STD")
    elif not rev_file:
        st.warning("Please upload Vevo .csv REV")
    else:
        ## Reads all the uploaded files
        all_std_data = []
        all_rev_data = []

        ## Reads all the files in each folder
        for file in rev_file:
            revf = pd.read_csv(file, names=range(150), engine='python', skip_blank_lines=False)

        for file in std_file:
            stdf = pd.read_csv(file, names=range(150), engine='python', skip_blank_lines=False)
        
        ## Checks longitudinal strain of one image but I want to make it do multiple 
            findtime_std=pd.to_numeric (stdf.iloc[100 , 1:101], errors="coerce")
            findrad_std= pd.to_numeric(stdf.iloc[287 , 1:101], errors="coerce")
            findlong_std= pd.to_numeric(stdf.iloc[300 , 1:101], errors="coerce")

        ## Finds all the data points and put into one place
            file_df = pd.DataFrame({"Time": findtime_std.values, "Radial Strain": findrad_std.values, "Longitudinal Strain": findlong_std.values, "File": file.name})
            all_std_data.append(file_df)

        combined_std_df = pd.concat(all_std_data, ignore_index=True)

        fig_rad = px.line(combined_std_df, x="Time", y="Radial Strain", title='Radial Strain Rate', color='File')
        fig_long = px.line(combined_std_df, x="Time", y="Longitudinal Strain", title='Longitudinal Strain Rate', color='File')

        st.plotly_chart(fig_rad)
        st.plotly_chart(fig_long)


        ## Find data and put it on here as well

        all_analysis_data = []

        for std_file_item, rev_file_item in zip(std_file, rev_file):

            std_file_item.seek(0)
            stdf = pd.read_csv( std_file_item, names=range(150), engine="python", skip_blank_lines=False)

            rev_file_item.seek(0)
            revf = pd.read_csv( rev_file_item, names=range(150), engine="python", skip_blank_lines=False)


            smv_std_rad = pd.to_numeric (stdf.iloc[24 , 7], errors="coerce")
            dis_std_rad = pd.to_numeric (stdf.iloc[32 , 7], errors="coerce")
            strain_std_rad = pd.to_numeric (stdf.iloc[40 , 7], errors="coerce")
            smsr_std_rad = pd.to_numeric (stdf.iloc[48 , 7], errors="coerce")
            smv_std_long = pd.to_numeric (stdf.iloc[57 , 7], errors="coerce")
            dis_std_long = pd.to_numeric (stdf.iloc[65 , 7], errors="coerce")
            strain_std_long = pd.to_numeric (stdf.iloc[73 , 7], errors="coerce")
            smsr_std_long = pd.to_numeric (stdf.iloc[81 , 7], errors="coerce")
            

            dmv_rev_rad = pd.to_numeric (revf.iloc[24 , 7], errors="coerce")
            dmsr_rev_rad = pd.to_numeric (revf.iloc[48 , 7], errors="coerce")
            dmv_rev_long = pd.to_numeric (revf.iloc[57 , 7], errors="coerce")
            dmsr_rev_long = pd.to_numeric (revf.iloc[81 , 7], errors="coerce")

            file_all_df = pd.DataFrame([{ "SMV STD Radial": smv_std_rad, "DIS STD Radial": dis_std_rad, "Strain STD Radial": strain_std_rad, "SMSR STD Radial": smsr_std_rad, "SMV STD Longitudinal": smv_std_long, "DIS STD Longitudinal": dis_std_long, "Strain STD Longitudinal": strain_std_long, "SMSR STD Longitudinal": smsr_std_long, "DMV REV Radial": dmv_rev_rad, "DMSR REV Radial": dmsr_rev_rad, "DMV REV Longitudinal": dmv_rev_long, "DMSR REV Longitudinal": dmsr_rev_long, "File": std_file_item.name }])
            all_analysis_data.append(file_all_df)

        combined_df = pd.concat(all_analysis_data, ignore_index=True)

        melted_df = combined_df.melt(id_vars=["File"], var_name="Metric", value_name="Value")

        fig_strain_analysis = px.line(melted_df,x="Metric",y="Value", title="Echo Analysis Waveform", color="File", markers=True)
        st.plotly_chart(fig_strain_analysis)


        ## take out csv data 
        st.subheader("Echo Analysis Results")
        st.dataframe(combined_df)

        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")                
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.text("")
        st.subheader("[secret.com](https://www.youtube.com/watch?v=dQw4w9WgXcQ)")







        





        
        





