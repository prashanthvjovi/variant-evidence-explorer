import pandas as pd
import streamlit as st

st.set_page_config(page_title="Variant Evidence Explorer", layout="wide")

st.title("Variant Evidence Explorer")
st.write("Search and filter sample clinical variant evidence.")

@st.cache_data
def load_data():
    return pd.read_csv("data/sample_data.csv")

df = load_data()

query = st.text_input("Search by gene, variant, or disease")

if query:
    q = query.lower()
    filtered_df = df[
        df["gene"].str.lower().str.contains(q) |
        df["variant"].str.lower().str.contains(q) |
        df["disease"].str.lower().str.contains(q)
    ]
else:
    filtered_df = df.copy()

st.subheader("Results")
st.dataframe(filtered_df, use_container_width=True)

st.subheader("Summary")
st.write(f"Total matching records: {len(filtered_df)}")

if not filtered_df.empty:
    top_hit = filtered_df.iloc[0]
    st.markdown("### Top Match")
    st.write(f"**Gene:** {top_hit['gene']}")
    st.write(f"**Variant:** {top_hit['variant']}")
    st.write(f"**Disease:** {top_hit['disease']}")
    st.write(f"**Evidence Summary:** {top_hit['evidence_summary']}")
    st.write(f"**Source:** {top_hit['source_title']} ({top_hit['source_year']})")
    st.write(f"**Confidence Score:** {top_hit['confidence_score']}")

csv = filtered_df.to_csv(index=False).encode("utf-8")
st.download_button(
    "Download filtered results as CSV",
    data=csv,
    file_name="filtered_variant_evidence.csv",
    mime="text/csv"
)