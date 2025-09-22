
import os, pickle, glob
from sentence_transformers import SentenceTransformer
import numpy as np
import re

MODEL = 'sentence-transformers/all-MiniLM-L6-v2'
INDEX_FILE = os.path.join(os.path.dirname(__file__), '..', 'saved_model', 'task3_index.pkl')

def get_model():
    return SentenceTransformer(MODEL)

def build_index():
    model = get_model()
    texts = []
    sources = []
    for f in glob.glob(os.path.join(os.path.dirname(__file__), '..', 'data', '*.txt')):
        with open(f, 'r', encoding='utf-8') as fh:
            texts.append(fh.read())
            sources.append(os.path.basename(f))
    if len(texts)==0:
        return 0
    emb = model.encode(texts, show_progress_bar=False)
    with open(INDEX_FILE, 'wb') as f:
        pickle.dump({'texts':texts, 'emb':emb, 'sources':sources}, f)
    return len(texts)

def load_index():
    if os.path.exists(INDEX_FILE):
        with open(INDEX_FILE,'rb') as f:
            return pickle.load(f)
    return {'texts':[], 'emb': np.array([]), 'sources':[]}

def cosine_sim(a,b):
    return np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b)+1e-10)

def retrieve(query, top_k=3):
    data = load_index()
    if len(data['texts'])==0:
        return []
    model = get_model()
    qv = model.encode([query], show_progress_bar=False)[0]
    sims = np.array([cosine_sim(qv, e) for e in data['emb']])
    idx = sims.argsort()[-top_k:][::-1]
    return [{'text': data['texts'][i], 'score': float(sims[i]), 'source': data['sources'][i]} for i in idx]

# Simple entity extraction using keyword list (can be extended with spaCy/MedSpacy)
MED_KEYWORDS = ['fever','cough','diabetes','cancer','headache','treatment','symptom','pain','inflammation']

def extract_entities(text):
    found = []
    for kw in MED_KEYWORDS:
        if re.search(r'\b'+re.escape(kw)+r'\b', text, flags=re.I):
            found.append(kw)
    return list(set(found))
