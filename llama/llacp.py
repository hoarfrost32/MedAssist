from llama_cpp import Llama
from sentence_transformers import SentenceTransformer
model = SentenceTransformer('intfloat/e5-large-v2')
from flask import Flask, request
from flask_cors import CORS
import sqlite3
import sqlite_vss
import json
import subprocess

import json
llm = Llama(model_path="Wizard-Vicuna-7B-Uncensored.Q4_K_M.gguf", n_ctx=4096, n_batch=2096)

plen = len("passage: ")
db = sqlite3.connect('./embeddings.db')
db.enable_load_extension(True)
sqlite_vss.load(db)

def get_embedding(que):
    q = "".join(["query: ", que])
    out = subprocess.run(['llm', 'similar', 'medical-query', '-d' ,'./embeddings.db' ,'-c', q, '-n', '1'], capture_output=True, text=True, check=True)
    js = json.loads(out.stdout)
    return js['content']
    


# prompt = """You are an AI assistant providing helpful medical advice and suggestions. You are given the following extracted parts of a medical help document and a question. Provide a conversational answer, advice and suggestions based on the context provided.
# If you can't find the answer in the context below, just say "Hmm, I'm not sure." Don't try to make up an answer.
# If the question is not related to the context, politely respond that you are tuned to only answer questions that are related to the context.
# Question: {query}
# ========= Start Context =========
# {context}
# ========= End Context =========
# Answer:
# """
prompt = """A chat between a curious user seeking medical help and an artificial intelligence medical assistant. 
The assistant gives helpful, detailed, and polite advice, suggestions and answers to the user's questions, based on the context given below. 
Context:
{context}

USER: {query} 
ASSISTANT:"""



def qu(q):
    print(q)
    embedding = get_embedding(q)
    embedding = embedding[plen:]

    full = prompt.format(context=embedding, query=q)
    print(full)

    output = llm(full, max_tokens=512)
    # output = subprocess.run(['llm', '-m', 'l2c'], capture_output=True, text=True, check=True, input=full).stdout

    print(output)
    return output["choices"][0]["text"]


app = Flask(__name__)
CORS(app)

@app.post('/getpassage')
def getpassage():
    q = request.json['q']
    return 200, {'passage': get_embedding(q)}

@app.post("/query")
def query():
    q = request.json["q"]
    if not q:
        return 400
    else:
        return {'ans':qu(q)}
    
if __name__ == '__main__':
    app.run(host='0.0.0.0',threaded=False, processes=1)

