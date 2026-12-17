import streamlit as st
import pandas as pd
import plotly.express as px
from scipy import signal
import numpy as np

st.title("TSN Echo Analysis ⭐⭐⭐")

st.markdown(
    "This website was built specifically for Echo Analysis, please do not upload other files!"
)

std_file = st.file_uploader("Upload Vevo .csv STD file", type=["csv"], accept_multiple_files=True)
rev_file = st.file_uploader("Upload Vevo .csv REV file", type=["csv"], accept_multiple_files=True)

def align_to_reference(ref_series, target_series, circular=True):
  """Aligns target_series to ref_series using cross-correlation."""
  # Drop NaNs for correlation calculation
  ref_clean = pd.Series(ref_series).dropna().values
  tar_clean = pd.Series(target_series).dropna().values

  if len(ref_clean) < 2 or len(tar_clean) < 2:
    return target_series

  # Normalize signals (zero mean, unit variance)
  ref_std = np.std(ref_clean)
  tar_std = np.std(tar_clean)
  if ref_std == 0 or tar_std == 0:
    return target_series

  ref_norm = (ref_clean - np.mean(ref_clean)) / ref_std
  tar_norm = (tar_clean - np.mean(tar_clean)) / tar_std

  # Compute cross-correlation and find optimal lag
  corr = signal.correlate(ref_norm, tar_norm, mode="full")
  lags = signal.correlation_lags(len(ref_norm), len(tar_norm), mode="full")
  best_lag = lags[np.argmax(corr)]

  # Apply shift to the valid data
  if circular:
    # Wraps the heartbeat cycle around so no data is lost at the edges
    shifted_clean = np.roll(tar_clean, best_lag)
  else:
    # Pads edges with NaN instead of wrapping
    shifted_clean = np.full_like(tar_clean, np.nan, dtype=float)
    if best_lag > 0:
      shifted_clean[best_lag:] = tar_clean[:-best_lag]
    elif best_lag < 0:
      shifted_clean[:best_lag] = tar_clean[-best_lag:]
    else:
      shifted_clean = tar_clean.copy()

  # Re-insert into original array length (preserving trailing NaNs if any)
  result = np.full_like(target_series, np.nan, dtype=float)
  result[: len(shifted_clean)] = shifted_clean
  return result


start_analysis = st.button("Start Analysis")

if start_analysis:
    if not std_file and not rev_file:
        st.warning("Please upload both files to continue.")
    elif not std_file:
        st.warning("Please upload Vevo .csv STD")
    elif not rev_file:
        st.warning("Please upload Vevo .csv REV")
    else: 
        all_std_data = []

        ref_time = None
        ref_rad = None 
        ref_long = None

        align_phases = st.checkbox("Auto-align strain phases", value=True)

        if len(std_file) < 2 and align_phases:
            st.info("Upload 2 or more STD files to see the curves auto-align to the " " first file.")

        for i, file in enumerate(std_file):
            file.seek(0)
            stdf = pd.read_csv(file, names=range(150), engine="python", skip_blank_lines=False)
            findtime_std = pd.to_numeric(stdf.iloc[100, 1:101], errors="coerce").values
            findrad_std = pd.to_numeric(stdf.iloc[287, 1:101], errors="coerce").values
            findlong_std = pd.to_numeric(stdf.iloc[300, 1:101], errors="coerce").values

        if i == 0:
            # File 1 sets the baseline separately for Radial and Longitudinal
            ref_time = findtime_std
            ref_rad = findrad_std
            ref_long = findlong_std
        elif align_phases:
            # Graph 1: Align this file's Radial curve to File 1's Radial curve
            findrad_std = align_to_reference(ref_rad, findrad_std, circular=True)
            # Graph 2: Independently align this file's Longitudinal curve to File 1's Longitudinal curve
            findlong_std = align_to_reference(ref_long, findlong_std, circular=True)

            # Snap to File 1's Time axis so the shifted peaks line up horizontally
            findtime_std = ref_time

        file_df = pd.DataFrame({
          "Time": findtime_std,
          "Radial Strain": findrad_std,
          "Longitudinal Strain": findlong_std,
          "File": file.name,
        })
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

