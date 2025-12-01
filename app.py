"""The Module contains code for the streamlit frontend"""
import streamlit as st
from src.manager import Manager
import time
import random

# In recent years, urban gardening has gained significant popularity as more people seek sustainable and locally
# sourced food options. By transforming vacant lots, rooftops, and even small balconies into productive green 
# spaces, city dwellers can grow fresh fruits, vegetables, and herbs while also contributing to environmental 
# benefits such as improved air quality and reduced urban heat. Urban gardening not only promotes healthier eating 
# habits but also fosters community engagement, as neighbors often collaborate on shared plots or exchange tips and 
# produce. Moreover, these green initiatives can help mitigate some of the negative impacts of urbanization, 
# including stormwater runoff and biodiversity loss, making cities more resilient and livable.



CLIENT_URL = 'EmadCodesPy/my-t5-api'
manager = Manager(CLIENT_URL)


st.title('Text Summarizer')
st.divider()


def make_stream(message):
    for letter in message:
        yield letter
        time.sleep(0.005)

test = st.button('Test me')
examples = ['In recent years, urban gardening has gained significant popularity as more people seek sustainable and locally sourced food options. By transforming vacant lots, rooftops, and even small balconies into productive green spaces, city dwellers can grow fresh fruits, vegetables, and herbs while also contributing to environmental benefits such as improved air quality and reduced urban heat. Urban gardening not only promotes healthier eating habits but also fosters community engagement, as neighbors often collaborate on shared plots or exchange tips and produce. Moreover, these green initiatives can help mitigate some of the negative impacts of urbanization, including stormwater runoff and biodiversity loss, making cities more resilient and livable.',
            'The rise of renewable energy has transformed the global energy landscape over the past decade. Solar, wind, and hydroelectric power have seen exponential growth due to declining costs and increasing governmental incentives. Many countries are setting ambitious targets to reduce carbon emissions, aiming for a transition away from fossil fuels. This shift not only addresses climate change but also creates new economic opportunities in emerging green technologies.',
            'Urbanization continues to reshape human societies, with more than half of the world’s population now living in cities. This concentration of people brings both opportunities and challenges. Cities can drive innovation, cultural exchange, and economic growth, but they also face significant pressures on infrastructure, housing, and public services. Effective urban planning is crucial to balance these competing demands and ensure sustainable development.',
            'The rapid advancement of artificial intelligence (AI) has profound implications across multiple industries. From healthcare to finance, AI systems are improving efficiency, decision-making, and customer experiences. However, ethical concerns arise regarding bias, privacy, and job displacement. Policymakers, companies, and researchers must work together to establish frameworks that encourage innovation while protecting societal interests.',
            'Education is evolving in response to technological, economic, and social changes. Digital platforms, online learning, and interactive tools are expanding access to knowledge beyond traditional classrooms. Lifelong learning is becoming essential as individuals adapt to shifting job markets and acquire new skills. Nevertheless, ensuring equitable access and maintaining quality remain key challenges for educators and governments alike.']

with st.container(border=True):
    prompt = st.chat_input('Your text')
    if test:
        prompt = examples[random.randint(0,4)]

    if prompt and prompt != '':
        st.chat_message('user').markdown(prompt)
        ready_prompt = manager.build_prompt(input_prompt=prompt)
        
        response = manager.get_response(ready_prompt)
        
        st.chat_message('assistant').write_stream(make_stream(response))

with st.sidebar:
    st.title('Settings')
    st.divider()
    st.markdown('Work in progress')
