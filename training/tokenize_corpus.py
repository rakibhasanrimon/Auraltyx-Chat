# Auraltyx Chat / Auraltyx AI 100M
# Copyright (c) 2026 Rakib Hasan Rimon. All Rights Reserved.
# Developer: Rakib Hasan Rimon | rakibhasanrimon77@gmail.com | https://rakibhasanrimon.wordpress.com/
import sys, os, json, numpy as np
sys.path.insert(0,'pylibs3')
import sentencepiece as spm
sp=spm.SentencePieceProcessor(model_file='data/sp.model')
print({s:sp.piece_to_id(s) for s in ['<unk>','<s>','</s>','<|user|>','<|assistant|>','<|end|>','<|pad|>']})
os.makedirs('data/tokens',exist_ok=True)
stats={}
for name in ['bangla','simple_wiki','gutenberg','grammar_books']:
    text=open(f'data/text/{name}.txt',encoding='utf-8').read()
    # encode in chunks by lines to avoid huge sentence issues; <|end|> in text is user symbol
    ids=[]
    for line in text.split('\n'):
        if line.strip(): ids.extend(sp.encode(line))
    arr=np.array(ids,dtype=np.uint16); arr.tofile(f'data/tokens/{name}.bin')
    stats[name]=len(ids); print(name,len(ids),flush=True)
# QA packed later from jsonl
json.dump(stats,open('data/tokens/stats.json','w'),indent=1)
