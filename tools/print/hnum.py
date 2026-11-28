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
        for i, h in enumerate(H):
            if nums[i] is None:
                p = next((nums[j] for j in range(i - 1, -1, -1) if nums[j] is not None), 0)
                n = next((nums[j] for j in range(i + 1, len(H)) if nums[j] is not None), p + 1)
                _FIX[h['hadithnumber']] = p + 1 if p + 1 < n else p
    return _FIX


def std_number(collection, h):
    a = h.get('arabicnumber')
    if a:
        return str(int(float(a)))
    if collection == 'muslim':
        return str(_muslim_fix().get(h['hadithnumber'], h['hadithnumber']))
    return str(h['hadithnumber'])
