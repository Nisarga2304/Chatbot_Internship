
# Sentiment analyzer with fallback
def try_import_transformers():
    try:
        from transformers import pipeline
        return pipeline
    except Exception as e:
        return None

def try_import_textblob():
    try:
        from textblob import TextBlob
        return TextBlob
    except Exception as e:
        return None

_pipeline = None
_TextBlob = None

def get_pipeline():
    global _pipeline, _TextBlob
    if _pipeline is None:
        pl = try_import_transformers()
        if pl is not None:
            try:
                _pipeline = pl('sentiment-analysis')
            except Exception:
                _pipeline = None
    if _TextBlob is None:
        _TextBlob = try_import_textblob()
    return _pipeline, _TextBlob

def analyze_sentiment(text):
    pl, TB = get_pipeline()
    if pl is not None:
        try:
            r = pl(text)[0]
            label = r.get('label','').lower()
            score = float(r.get('score',0.0))
            if 'neg' in label:
                return 'negative', score
            elif 'pos' in label:
                return 'positive', score
            else:
                return 'neutral', score
        except Exception:
            pass
    if TB is not None:
        tb = TB(text)
        polarity = tb.sentiment.polarity
        if polarity > 0.1:
            return 'positive', polarity
        elif polarity < -0.1:
            return 'negative', polarity
        else:
            return 'neutral', polarity
    # fallback
    # simple heuristic
    lowered = text.lower()
    if any(w in lowered for w in ['good','great','love','excellent','happy']):
        return 'positive', 0.6
    if any(w in lowered for w in ['bad','hate','terrible','sad','awful']):
        return 'negative', 0.6
    return 'neutral', 0.5
