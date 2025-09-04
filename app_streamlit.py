import streamlit as st
import pandas as pd
import joblib

model = joblib.load("model_mllbb.joblib")

st.title("Machine Learning Classification")
st.markdown("Aplkasi Machiine Learning Sederhana")

kill =  st.slider("Jumlah Kill",0,20)
assist = st.slider("jumlah Assist",0,20)
death = st.slider("jumlah Death",0,20)
turret = st.slider("jumlah Turret",0,20)

if st.button("Prediksi"):
	data_baru = pd.DataFrame([[kill,assist,death,turret]], columns=["kill","assist","death","turret"])
	
	hasil = model.predict(data_baru)[0]
	if hasil  == "penyerang":
		st.success(f"Hasil Prediksinya : {hasil}")
	else:
		st.error(f"Hasil Prediksinya: {hasil}")
	st.balloons()

st.caption("Dibuat dengan :heart: dan :smile: oleh Kansa Aulia Rahmadhani")