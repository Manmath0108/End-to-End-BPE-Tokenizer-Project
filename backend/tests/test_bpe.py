import pytest 
from app.bpe_tokenizer import learn_bpe, tokenize_sentence

def test_bpe_tokenizer():
    corpus = ["low", "lower", "newest", "widest"]
    merges, vocab = learn_bpe(corpus, num_merges=10)

    sentence = "I enjoy Tokenization"
    tokens = tokenize_sentence(sentence, merges)

    assert isinstance(tokens, list)
    assert all(isinstance(word_tokens, list) for word_tokens in tokens)
    assert len(tokens) > 0