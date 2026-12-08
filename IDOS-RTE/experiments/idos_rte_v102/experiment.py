"""Finite deterministic toy experiment: temporal composition of a binary channel."""
from itertools import product, permutations
import json

def capacity(words, decode):
    return len({decode(w) for w in words})

def run():
    alphabet=(0,1)
    rows=[]
    for n in (1,2,3):
        words=list(product(alphabet,repeat=n))
        for mode in ('last_only','history'):
            decode=(lambda w:w[-1]) if mode=='last_only' else (lambda w:w)
            c=capacity(words,decode)
            rows.append(dict(length=n,observer=mode,distinct=c,accuracy_four=min(c,4)/4,accuracy_eight=min(c,8)/8))
    # Search for a codebook without preassigning meaning to words.
    words=list(product(alphabet,repeat=2))
    successes=0
    for targets in permutations(range(4)):
        learned={}
        for target in targets:
            for word in words:
                # Synthetic environment supplies a target-specific success signal.
                if word==words[target]:
                    learned[target]=word;break
        assert len(set(learned.values()))==4
        # Reuse the formed codebook as composable units with one extra action.
        expanded={(target,b):word+(b,) for target,word in learned.items() for b in alphabet}
        assert len(set(expanded.values()))==8
        successes+=1
    return dict(capacity=rows,codebook_orders_verified=successes,limitations=['Binary alphabet and time segmentation fixed','Target-specific feedback supplied by designer','History observer and composition operator predefined','No autonomous invention of observation or composition rules'])
if __name__=='__main__':
    print(json.dumps(run(),indent=2))
