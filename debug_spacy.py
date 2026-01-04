import spacy
nlp = spacy.load("en_core_web_sm")
texts = ["read test_read.txt", "copy source.txt to dest.txt", "move to_move.txt to moved.txt", "show content of test_read.txt"]
for text in texts:
    doc = nlp(text.lower())
    print(f"\nText: {text}")
    for token in doc:
        print(f"Token: {token.text}, Lemma: {token.lemma_}, Pos: {token.pos_}")
