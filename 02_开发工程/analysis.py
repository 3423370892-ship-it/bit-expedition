import pathlib,pypdfium2 as pdf
files=sorted(pathlib.Path('notes').glob('*.pdf'))
for i,pages in [(2,[32,35,47,48,54,58]),(3,[31,32,51]),(4,[61,62,66,96]),(9,[16,44,46,47,50])]:
 a=files[i].with_suffix('.txt').read_text(encoding='utf8').splitlines()
 for j in pages: print(a[j-1][:140])
