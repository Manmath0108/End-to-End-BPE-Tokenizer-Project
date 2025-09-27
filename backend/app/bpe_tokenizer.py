from collections import Counter
from typing import List, Tuple, Dict

def get_vocab_from_corpus(corpus: List[str]) -> Counter:
    vocab = Counter()
    for word in corpus:
        chars = list(word) + ["</w>"]
        vocab[" ".join(chars)] += 1
    return vocab

def get_stats(vocab: Counter) -> Counter:
    pairs = Counter()
    for word, freq in vocab.items():
        symbols = word.split()
        for i in range(len(symbols)-1):
            pairs[(symbols[i], symbols[i+1])] += freq
    return pairs

def merge_vocab(pair: Tuple[str, str], vocab: Counter) -> Counter:
    bigram = " ".join(pair)
    replacement = "".join(pair)
    new_vocab = Counter()
    for word, freq in vocab.items():
        new_word = word.replace(bigram, replacement)
        new_vocab[new_word] = freq
    return new_vocab

def learn_bpe(corpus: List[str], num_merges: int = 10) -> Tuple[List[Tuple[str, str]], Counter]:
    vocab = get_vocab_from_corpus(corpus)
    merges = []
    for _ in range(num_merges):
        pairs = get_stats(vocab)
        if not pairs:
            break
        best_pair, _ = pairs.most_common(1)[0]
        vocab = merge_vocab(best_pair, vocab)
        merges.append(best_pair)
    return merges, vocab

def apply_merges_to_word(word: str, merges: List[Tuple[str, str]]) -> List[str]:
    word_tokens = list(word) + ["</w>"]
    token_str = " ".join(word_tokens)
    for a, b in merges:
        bigram = f"{a} {b}"
        token_str = token_str.replace(bigram, a+b)
    return token_str.split()

def tokenize_sentence(sentence: str, merges: List[Tuple[str, str]]) -> List[List[str]]:
    return [apply_merges_to_word(word, merges) for word in sentence.strip().split()]