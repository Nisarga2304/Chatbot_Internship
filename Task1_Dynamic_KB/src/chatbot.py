
import os, pickle, glob
from sentence_transformers import SentenceTransformer
import numpy as np

MODEL_NAME = 'sentence-transformers/all-MiniLM-L6-v2'
INDEX_FILE = os.path.join(os.path.dirname(__file__), '..', 'saved_model', 'index.pkl')

def ensure_model():
    return SentenceTransformer(MODEL_NAME)

def build_index():
    model = ensure_model()
    texts, sources = [], []
    for f in glob.glob(os.path.join(os.path.dirname(__file__), '..', 'data', '*')):
        with open(f, 'r', encoding='utf-8') as fh:
            texts.append(fh.read())
            sources.append(os.path.basename(f))
    emb = model.encode(texts, show_progress_bar=False)
    with open(INDEX_FILE, 'wb') as f:
        pickle.dump({'texts': texts, 'emb': emb, 'sources': sources}, f)
    return texts

def load_index():
    if os.path.exists(INDEX_FILE):
        with open(INDEX_FILE,'rb') as f:
            return pickle.load(f)
    else:
        return {'texts':[], 'emb': np.array([]), 'sources':[]}

def retrieve(query, top_k=3):
    data = load_index()
    model = ensure_model()
    qv = model.encode([query], show_progress_bar=False)[0]
    if data['emb'].size==0:
        return []
    sims = np.dot(data['emb'], qv) / (np.linalg.norm(data['emb'], axis=1)*np.linalg.norm(qv)+1e-10)
    idx = sims.argsort()[-top_k:][::-1]
    return [data['texts'][i] for i in idx]

def add_document(path):
    data = load_index()
    model = ensure_model()
    with open(path, 'r', encoding='utf-8') as f:
        txt = f.read()
    vec = model.encode([txt], show_progress_bar=False)[0]
    if data['emb'].size==0:
        new_emb = np.array([vec])
        texts = [txt]
    else:
        new_emb = np.vstack([data['emb'], vec])
        texts = data['texts'] + [txt]
    with open(INDEX_FILE,'wb') as f:
        pickle.dump({'texts': texts, 'emb': new_emb, 'sources': data.get('sources',[])+[os.path.basename(path)]}, f)
    return True
