from fastapi import FastAPI
from pydantic import BaseModel
from bpe_tokenizer import learn_bpe, tokenize_sentence

app = FastAPI(title="BPE Tokenizer API", version="0.1.0")

corpus = ["low", "lower", "newest", "widest", "enjoy", "token", "tokenization"]

merges, vocab = learn_bpe(corpus, num_merges=10)

class SentenceInput(BaseModel):
    sentence: str

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/tokenize")
def tokenize(data: SentenceInput):
    tokens = tokenize_sentence(data.sentence, merges)
    return {
        "input_sentence": data.sentence,
        "tokens": tokens,
        "num_merges": len(merges)
    }