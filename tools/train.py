"""Train a compact latent semantic space from a small authored corpus."""
from pathlib import Path
import json, subprocess, re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.decomposition import TruncatedSVD
import numpy as np
root=Path(__file__).resolve().parents[1]
raw=subprocess.check_output(['node','--input-type=module','-e',"import {notes,appetites} from './site/notes.js';console.log(JSON.stringify({notes,appetites}))"],cwd=root)
data=json.loads(raw)
contexts=[
 'a beginning start first opening create new idea sketch prototype blank page',
 'make build making maker craft work tool design create piece hand construction',
 'wonder strange surprising unexpected curious magic imagine possible dream mystery',
 'quiet silence still calm slow gentle subtle pause attention listen whisper',
 'friend together shared connect connection conversation meet another relationship language',
 'water river creek stream flow current low rain ocean wave water',
 'bird feather wing sky flight air creature animal song phrase',
 'remember memory past time old familiar history return carry',
 'light sun bright shadow dark glow color frame shape',
 'door opening room place house home space window threshold',
 'word language speech letter page story writing sentence read voice',
 'look notice see observe attention view detail pattern find discover',
 'kind kindness care gentle help trust welcome feeling feel',
 'wrong mistake fail experiment risk change surprise learn possible',
 'small tiny little detail quiet slow pause subtle',
 'large enormous wide world many together collect more big',
 'pattern repeat rhythm regular same change difference similarity',
 'edge boundary limit frame outside inside close distance',
 'listen sound hear music voice bird phrase quiet conversation',
 'choose choice decision possible option preference first close',
]
docs=contexts+[p for n in data['notes'] for p in re.split(r'[.\n]+',n['text']) if p.strip()]
# Each paragraph supplies an additional shared context.
docs += [p for n in data['notes'] for p in n['text'].split('\n\n')]
v=TfidfVectorizer(stop_words='english',ngram_range=(1,1),sublinear_tf=True)
x=v.fit_transform(docs)
svd=TruncatedSVD(n_components=32,random_state=4)
t=svd.fit_transform(x); words=svd.components_.T
words=words/(np.linalg.norm(words,axis=1,keepdims=True)+1e-8)
encoded={word:[round(float(i),3) for i in words[idx]] for word,idx in v.vocabulary_.items()}
(root/'site/meaning.json').write_text(json.dumps(encoded,separators=(',',':')))
print(len(encoded),'words',len(docs),'contexts')
