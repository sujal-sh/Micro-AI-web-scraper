import streamlit as st
from scrape import scrape_website, split_dom_content, clean_body_content, extract_body_content
from parse import parse_with_ollama

st.title("scraper")
url = st.text_input("enter a url you want to scrape")

if st.button("scrape it "):
    st.write("scraping boss")
    result = scrape_website(url)
    
    body_content = extract_body_content(result)
    cleaned_content = clean_body_content(body_content)

#here we are storing the cleaned data as session with the name of dom_content
    st.session_state.dom_content = cleaned_content

    with st.expander("view dom content"):
        st.text_area("dom content", cleaned_content, height=300)

if "dom_content" in st.session_state:
    parse_description = st.text_area("describe what you want to parse?")

    if st.button("parse content"):
        if parse_description:
            st.write("kar rha hu janeman")

            dom_chunks = split_dom_content(st.session_state.dom_content)
            result = parse_with_ollama(dom_chunks, parse_description)
            st.write(result)
            
            
