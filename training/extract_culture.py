# Auraltyx Chat / Auraltyx AI 100M
# Copyright (c) 2026 Rakib Hasan Rimon. All Rights Reserved.
# Developer: Rakib Hasan Rimon | rakibhasanrimon77@gmail.com | https://rakibhasanrimon.wordpress.com/
import sys, numpy as np
sys.path.insert(0,'pylibs'); sys.path.insert(0,'pylibs3')
import pyarrow.parquet as pq
import sentencepiece as spm
KEYS=["বাংলাদেশ","বাংলা ভাষা","পহেলা বৈশাখ","ভাষা আন্দোলন","মুক্তিযুদ্ধ","রবীন্দ্রনাথ","নজরুল","লালন","বাউল","সুন্দরবন","পদ্মা","মেঘনা","যমুনা","শাপলা","ইলিশ","রিকশা","শাড়ি","উৎসব","ঋতু","ঢাকা","সংস্কৃতি","লোকসংগীত","পিঠা"]
sp=spm.SentencePieceProcessor(model_file='data/sp.model')
f=pq.ParquetFile('data/raw/bangla_corpus_train.parquet')
ids=[]; docs=0
for batch in f.iter_batches(batch_size=2000, columns=['text','title','quality_score']):
    for r in batch.to_pylist():
        t=r['text'] or ''
        if (r['quality_score'] or 0)<0.85 or len(t)<300: continue
        hay=(r['title'] or '')+' '+t[:2000]
        if sum(k in hay for k in KEYS)>=2:
            ids.extend(sp.encode(t)); ids.append(5); docs+=1
            if len(ids)>=2_500_000: break
    if len(ids)>=2_500_000: break
np.array(ids,dtype=np.uint16).tofile('data/tokens/culture.bin')
print('culture docs',docs,'tokens',len(ids))
