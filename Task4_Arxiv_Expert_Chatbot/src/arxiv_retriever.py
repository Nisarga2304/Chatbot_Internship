import os, pickle, glob
from sentence_transformers import SentenceTransformer
import numpy as np

MODEL = 'sentence-transformers/all-MiniLM-L6-v2'
INDEX_FILE = os.path.join(os.path.dirname(__file__), '..', 'saved_model', 't4_index.pkl')

def get_model():
    return SentenceTransformer(MODEL)

def build_index():
    model = get_model()
    texts = []
    metas = []
    for f in glob.glob(os.path.join(os.path.dirname(__file__), '..', 'data', '*.txt')):
        with open(f, 'r', encoding='utf-8') as fh:
            texts.append(fh.read())
            metas.append(os.path.basename(f))
    if len(texts)==0:
        return 0
    emb = model.encode(texts, show_progress_bar=False)
    with open(INDEX_FILE, 'wb') as f:
        pickle.dump({'texts':texts, 'emb':emb, 'metas':metas}, f)
    return len(texts)

def load_index():
    if os.path.exists(INDEX_FILE):
        with open(INDEX_FILE,'rb') as f:
            return pickle.load(f)
    return {'texts':[], 'emb': np.array([]), 'metas':[]}

def retrieve(query, top_k=5):
    data = load_index()
    if len(data['texts'])==0:
        return []
    model = get_model()
    qv = model.encode([query], show_progress_bar=False)[0]
    sims = np.dot(data['emb'], qv) / (np.linalg.norm(data['emb'], axis=1)*np.linalg.norm(qv)+1e-10)
    idx = sims.argsort()[-top_k:][::-1]
    return [{'text': data['texts'][i], 'meta': data['metas'][i], 'score': float(sims[i])} for i in idx]
