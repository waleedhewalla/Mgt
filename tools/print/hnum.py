"""Standard hadith number for an entry of the fawazahmed0 Arabic editions.
Muslim uses Abd al-Baqi numbering (arabicnumber); 344 variant entries lack it, and their number is
inferred from the neighbours (the gap between the previous and next numbered entries)."""
import json, os
D = os.environ.get('HADITH_DIR', '/tmp/claude-0/-home-user-Mgt/be2474ec-46f6-5fbc-9b19-f8201f104606/scratchpad/res/hadith')
_FIX = {}


def _muslim_fix():
    if not _FIX:
        H = sorted(json.load(open(f'{D}/ara-muslim.json'))['hadiths'], key=lambda h: h['hadithnumber'])
        nums = [int(float(h['arabicnumber'])) if h.get('arabicnumber') else None for h in H]
        raw = [h.get('arabicnumber') for h in H]
        for i, h in enumerate(H):
            if nums[i] is None:
                jp = next((j for j in range(i - 1, -1, -1) if nums[j] is not None), None)
                jn = next((j for j in range(i + 1, len(H)) if nums[j] is not None), None)
                p = nums[jp] if jp is not None else 0
                n = nums[jn] if jn is not None else p + 1
                if p + 1 < n:
                    _FIX[h['hadithnumber']] = p + 1      # a whole number is missing between the neighbours
                    continue
                # n = p + 1: the entry is a later variant of p, or one of the first variants of n.
                # If the next numbered entry is variant .0k of n, the k-1 entries right before it belong to n.
                k = 1
                if jn is not None and '.' in str(raw[jn]):
                    k = int(str(raw[jn]).split('.')[1][:2] or '1')
                _FIX[h['hadithnumber']] = n if jn is not None and jn - i <= k - 1 else p
    return _FIX


def std_number(collection, h):
    a = h.get('arabicnumber')
    if a:
        return str(int(float(a)))
    if collection == 'muslim':
        return str(_muslim_fix().get(h['hadithnumber'], h['hadithnumber']))
    return str(h['hadithnumber'])
