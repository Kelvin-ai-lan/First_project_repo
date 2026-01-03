from pathlib import Path

r = Path('pyt.txt')
#num = str(r)
context = 'I love programming.\n'
context += 'I love games.\n'
context += 'I love money' 
p = r.write_text(context)
print(p)