from pathlib import Path
import json

root = Path(__file__).resolve().parent
p = root / 'dist' / 'app.js'
s = p.read_text(encoding='utf-8')

def replace_once(old, new):
    global s
    assert s.count(old) == 1, (old[:100], s.count(old))
    s = s.replace(old, new)

replace_once("${g.tasks.every(t=>t.done)?'行动已全部完成。请根据新的表现记录评估，再确认目标是否达成。':'完成行动后，仍需要根据达成标准验证实际表现。'}", "${g.status==='已达成'?'已根据阶段评估确认达成。可以继续观察后续表现。':g.tasks.length&&g.tasks.every(t=>t.done)?'行动已全部完成。请根据新的表现记录评估，再确认目标是否达成。':g.tasks.length?'完成行动后，仍需要根据达成标准验证实际表现。':'为这个短期目标添加具体行动，并在完成后记录验证结果。'}")
replace_once("${g.tasks.map(t=>", "${g.tasks.map(t=>") if False else None
replace_once("</small></span></label>`).join('')}</div><div class=\"drawer-evaluation\">", "</small></span></label>`).join('')}</div><button class=\"btn ghost\" data-action=\"add-task\" style=\"margin-top:10px\">＋ 添加行动</button><div class=\"drawer-evaluation\">")
replace_once("${esc(editing?.criterion||'')}</textarea></div><div class=\"modal-actions\">", "${esc(editing?.criterion||'')}</textarea></div><label class=\"form-hint\" style=\"display:flex;gap:8px;align-items:center\"><input type=\"checkbox\" name=\"focus\" ${editing?.focus?'checked':''}>设为本阶段重点（中期目标）</label><div class=\"modal-actions\">")
replace_once("title,domain,deadline:v.deadline,baseline:", "title,domain,focus:v.level==='mid'&&v.focus==='on',deadline:v.deadline,baseline:")
replace_once("if(action==='evaluate')evaluationForm();", "if(action==='evaluate')evaluationForm();if(action==='add-task')taskForm();")
marker = "  document.addEventListener('click',event=>{"
task_function = '''  function taskForm(){const g=getGoal(openGoal);if(!g)return;openModal(modalHead('添加具体行动')+`<form id="task-form"><p class="section-caption">支持目标：${esc(g.title)}</p><div class="form-field"><label for="task-title">具体做什么？</label><input id="task-title" name="title" required maxlength="100" placeholder="写下一次可以执行的动作"></div><div class="form-field"><label for="task-when">时间与负责人</label><input id="task-when" name="when" required placeholder="例如：本周日，由孩子完成，家长讨论"></div><div class="modal-actions"><button type="button" class="btn" data-action="close-modal">取消</button><button class="btn primary" type="submit">添加行动</button></div></form>`);document.getElementById('task-form').addEventListener('submit',event=>{event.preventDefault();const v=Object.fromEntries(new FormData(event.currentTarget));if(!v.title.trim()||!v.when.trim()){toast('请填写行动内容与时间负责人。');return;}g.tasks=g.tasks||[];g.tasks.push({id:'t-'+Date.now(),title:v.title.trim(),when:v.when.trim(),done:false});save();modal.close();render();showGoal(g.id);toast('已添加支持目标的行动。');});}
'''
replace_once(marker, task_function + marker)
p.write_text(s, encoding='utf-8')
manifest = root / '.openai' / 'hosting.json'
v = json.loads(manifest.read_text(encoding='utf-8'))
v['static'] = {'directory': 'dist'}
manifest.write_text(json.dumps(v, indent=2)+'\n', encoding='utf-8')
print('Updated goal focus, actions, evaluation messaging, and static manifest.')
