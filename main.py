# Entry: name the final boss, one line. Prints the line exactly.
# Bounty: name the final boss.
import os

line = 'Vexhar, the Hollow Choir'
out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, 'entry.txt'), 'w', encoding='utf-8') as f:
    f.write(line)
print(line)
