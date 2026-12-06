from pathlib import Path
p = Path(__file__).resolve().parent / 'dist' / 'app.js'
s = p.read_text(encoding='utf-8')
old = "form.elements.level.addEventListener('change',updateParents);updateParents();"
new = "form.elements.level.addEventListener('change',()=>{updateParents();if(!editing)form.elements.deadline.value=form.elements.level.value==='long'?'2028-06-30':form.elements.level.value==='mid'?'2026-12-20':'2026-10-18';});updateParents();"
assert s.count(old) == 1
s = s.replace(old,new)
p.write_text(s,encoding='utf-8')
print('Aligned default dates with goal horizons.')
