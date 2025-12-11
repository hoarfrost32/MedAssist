from llama_cpp import Llama
from flask import Flask, request
import requests
import json
import subprocess

import json
llm = Llama(model_path="llama-2-7b-chat.Q4_K_S.gguf", n_ctx=4096)

plen = len("passage: ")

def get_embedding(que):
    res = requests.post('http://10.5.11.9:5000/getpassage', json={'q':que})
    return res.json()['passage']
    
    


prompt = """You are a virtual medical assistant trained to answer health-related questions. A user will ask you a medical query and you should provide a relevant and accurate answer based on the given context paragraph below. In addition to factual information, offer suggestions that could assist the user in understanding their condition and in seeking further medical help. The answer should be conversational and concise. If you don't know the answer, just say that you don't know.
If the question is not related to the context, politely respond that you are tuned to only answer questions that are related to the context.

### Context Paragraph:
{context}

### User Query: 
{query}

### Answer:"""

def qu(q):
    print(q)
    embedding = get_embedding(q)
    embedding = embedding[plen:]

    full = prompt.format(context=embedding, query=q)
    print(full)

    output = llm(full, stop=["Q:", "\n"])
    return output["choices"][0]["text"]


app = Flask(__name__)

@app.post("/query")
def query():
    q = request.form["q"]
    if not q:
        return 400
    else:
        return qu(q)
    
if __name__ == '__main__':
    app.run(threaded=False, processes=1)

