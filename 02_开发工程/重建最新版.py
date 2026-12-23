from pathlib import Path
p=Path(__file__).resolve().parent
parts=['header6a.v6', 'head7.v6', 'core6.v6', 'pcb.v6', 'move7.v6', 'flow7.v6', 'fight6a.v6', 'fight7b.v6', 'learning6.v6', 'helpers6.v6', 'bench7.v6', 'A6.v6', 'expB7.v6', 'C6.v6', 'studio7.v6', 'maps7.v6', 'kit7.v6', 'labA7.v6', 'labB7.v6', 'relay7.v6', 'game7.v6']
text=''.join((p/f).read_text(encoding='utf-8-sig') for f in parts)
out=p/'重新生成的九境探索版.html'
out.write_bytes(text.replace('\n','\r\n').encode('utf-8'))
print(out, '与归档版本一致' if out.read_bytes()==(p/'quest7.html').read_bytes() else '与归档版本不同')
