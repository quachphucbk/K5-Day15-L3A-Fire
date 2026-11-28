"""Count anonymized preclass chat metadata; never exports the raw corpus.

Usage: python3 evidence/count.py /path/to/data/preclass
Definitions were written before this script's first execution. This is an
exploratory analysis after a small schema inspection, not a preregistered study.
"""
import csv
import hashlib
import json
import sys
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path

root = Path(sys.argv[1])
paths = [root / name for name in ('learners.csv', 'events.csv', 'chat.csv')]
def rows(name):
    with (root/name).open(encoding='utf-8-sig', newline='') as f:
        yield from csv.DictReader(f)

accounts = sum(1 for _ in rows('learners.csv'))
active = {r['hv'] for r in rows('events.csv') if r['hv']}
chat = list(rows('chat.csv'))
ids = [r['id'] for r in chat]
if len(ids) != len(set(ids)):
    raise ValueError('Duplicate chat IDs: inspect before counting')
# No date filtering; count every supplied row. Each question is one row,
# not one unique person. A short question is <=20 Unicode characters as
# recorded in metadata; short does not imply ambiguous or low quality.
video = [r for r in chat if r['channel'] == 'video_question']
short = [r for r in video if int(r['do_dai_cau_hoi']) <= 20]
long = [r for r in video if int(r['do_dai_cau_hoi']) >= 500]
video_people = {r['hv'] for r in video if r['hv']}
missing_context = [r for r in video if not r['transcript']]
zero_reply = [r for r in video if int(r['do_dai_tra_loi']) == 0]
# Repeated help-seeking signal: current question follows a question from the
# same learner, same transcript, within <=10 minutes. Count current rows only;
# require a nonempty transcript. It does NOT mean previous answer failed.
last = {}
repeated = []
for r in sorted(video, key=lambda r: (r['asked_at'], r['id'])):
    if not r['hv'] or not r['transcript']:
        continue
    key = (r['hv'], r['transcript'])
    now = datetime.fromisoformat(r['asked_at'])
    if key in last and timedelta(0) <= now-last[key] <= timedelta(minutes=10):
        repeated.append(r)
    last[key] = now

def fraction(x, n):
    return {'x': x, 'N': n, 'pct': round(100*x/n, 2) if n else None}

# At most 5 original metadata excerpts, no learner ID, never raw question text.
# Deterministic first five IDs from short video questions, if fewer fill using
# first five video questions. No attempt to reconstruct original wording.
examples = sorted(short or video, key=lambda r: r['id'])[:5]
fields = ['id', 'channel', 'transcript', 'do_dai_cau_hoi', 'do_dai_tra_loi', 'asked_at']
result = {
    'definitions': 'All supplied rows; video_question subset; short <=20 chars; long >=500 chars; repeat <=10min same learner+transcript. Exploratory, thresholds set before aggregate run.',
    'source_sha256': {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
    'accounts': accounts, 'active_people': len(active), 'chat_rows': len(chat),
    'chat_channels': dict(Counter(r['channel'] for r in chat)),
    'video_questions': fraction(len(video), len(chat)),
    'video_people_among_active': fraction(len(video_people & active), len(active)),
    'short_video_questions': fraction(len(short), len(video)),
    'long_video_questions': fraction(len(long), len(video)),
    'video_questions_missing_transcript': fraction(len(missing_context), len(video)),
    'zero_length_video_replies': fraction(len(zero_reply), len(video)),
    'repeat_video_questions': fraction(len(repeated), len(video)),
    'examples': [{k: r[k] for k in fields} for r in examples],
    'limits': [
        'No raw question or answer text. Cannot measure ambiguity, correctness, citations, satisfaction or time saved.',
        'Repeat questions may be follow-up learning, not failure. Short questions may be clear in video context.',
        'Active learner denominator from events, not all registered accounts. Do not generalize to entire cohort.',
        'This supports contextual Q&A demand, not the original pain claim of wasted time searching passages.',
    ],
}
print(json.dumps(result, ensure_ascii=False, indent=2))
