"""The cat reviews its human: punctual feeder, chaotic life, one routine in the house — the cat's."""
import os

LINE = "You feed me at 6 a.m. sharp yet call your own life 'a work in progress' — I have seen your search history, and I am the only one in this house with a routine."

out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, 'entry.txt'), 'w', encoding='utf-8') as f:
    f.write(LINE + '\n')
print(LINE)
