import streamlit as st
from few_shot import FewShotPosts
from post_generator import generate_post


def main():
    st.title("LinkedIn Post Tag Unification")
    st.write("This app unifies LinkedIn post tags using a language model.")
    fs = FewShotPosts()
    col1, col2, col3 = st.columns(3)
    with col1:
        selected_tag = st.selectbox("Title",options=fs.get_tags())

    with col2:
        selected_language = st.selectbox("Language",options=["English","Hindi","Hinglish"])

    with col3:
        selected_length = st.selectbox("Length",options=["Short","Medium","Long"])


    if st.button("Generate"):
        post= generate_post(selected_length, selected_language, selected_tag)
        st.write(post)

if __name__ == "__main__":
    main()
