"""One-time migration of the six operator-owned manuscripts. Originals archived."""
from pathlib import Path
import json, re, shutil, hashlib

root = Path(__file__).resolve().parents[1]
source = Path(r'\\wsl.localhost\Pharos\home\pharos\Pharos\runtime\projects\real-quadratic-class-number-one')
project = 'real-quadratic-class-number-one'
base = root/'my_paper'/project
specs = [
 ('average-five-torsion','A logarithmic bound for average 5-torsion in real quadratic class groups','实二次域五阶扭结平均上界','Average_5_Torsion_in_Real_Quadratic_Class_Groups.pdf',None,'2026-12-12','gpt-6.3-astra'),
 ('gaussian-fluctuations','Gaussian fluctuations of quadratic L-values with prescribed small primes','指定小素数条件下二次 L 值的高斯波动','Gaussian fluctuations of quadratic Lvalues with prescribed small primes.pdf','paper/src','2026-12-04','gpt-6.2-astra'),
 ('weight-one-hecke','Real quadratic class groups in weight-one Hecke algebras','权一 Hecke 代数中的实二次域类群','Real quadratic class groups in weight-one Hecke algebras.pdf','manuscripts/weight-one/paper/src','2026-12-04','gpt-6.2-astra'),
 ('coprime-to-six','Real quadratic class numbers coprime to six in arithmetic progressions','算术级数中与六互素的实二次域类数','Real quadratic class numbers coprime to six in arithmetic progressions.pdf','manuscripts/sieve/paper/src','2026-12-04','gpt-6.2-astra'),
 ('mod-two-hecke','Real quadratic class numbers from mod-two Hecke kernels at two prime level','双素数水平模二 Hecke 核与实二次域类数','Real quadratic class numbers from mod-two Hecke kernels at two prime level.pdf','manuscripts/mod-two/paper/src','2026-12-04','gpt-6.2-astra'),
 ('principal-split-primes','Two principal split primes and the least other noninert prime in real quadratic fields','两个主分裂素数与最小其他非惰性素数','Two principal split primes and the least other noninert prime in  real quadratic fields.pdf','manuscripts/principal-primes/paper/src','2026-12-04','gpt-6.2-astra'),
]
def flatten(file, directory):
 text=file.read_text(encoding='utf8')
 def expand(m):
  f=directory/m[1]
  if not f.suffix: f=f.with_suffix('.tex')
  f=f.resolve()
  if not f.is_relative_to(directory.resolve()): raise ValueError(f)
  return '\n% Included from '+m[1]+'\n'+flatten(f,directory)+'\n'
 return re.sub(r'\\(?:input|include)\{([^}]+)\}',expand,text)

manifest=[]
for slug,title,zh,pdf,texdir,date,model in specs:
 d=base/slug; d.mkdir(parents=True,exist_ok=True)
 shutil.copyfile(root/'my_paper'/pdf,d/'main.pdf')
 if texdir:
  tex=flatten(source/texdir/'main.tex',source/texdir)
  (d/'main.tex').write_text(tex,encoding='utf8')
  original=source/texdir/'main.pdf'
  match=original.exists() and hashlib.sha256(original.read_bytes()).digest()==hashlib.sha256((d/'main.pdf').read_bytes()).digest()
  provenance=f'TeX：从 Pharos `{texdir}/main.tex` 及其引用章节展开为单文件。'+('PDF 与该源目录保存的 main.pdf 字节一致。' if match else 'PDF 保留原 my_paper 归档版本；TeX 为当前 Pharos 保存的版本，尚未逐页确认二者版本一致。')
 else:
  shutil.copyfile(root/'my_paper'/'Average_5_Torsion_in_Real_Quadratic_Class_Groups.tex',d/'main.tex')
  shutil.copyfile(root/'my_paper'/'Average_5_Torsion_in_Real_Quadratic_Class_Groups_STATUS.md',d/'STATUS.md')
  provenance='PDF 与 TeX 来自 2026-12-12 九页短文归档；详细证明审查范围见 STATUS.md。'
  match=True
 status='论文草稿 · 待独立审查'
 meta={'id':slug,'project':project,'title':title,'titleZh':zh,'date':date,'model':model,'status':status,'pdf':'main.pdf','tex':'main.tex','markdown':'README.md','statusFile':'STATUS.md' if not texdir else None,'source':texdir or 'paper/real-quadratic-five-torsion-note','sourcePdfMatch':match,'costGroup':'2026-12-04-five-papers' if texdir else None}
 (d/'paper.json').write_text(json.dumps(meta,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
 description=f'# {zh}\n\n{title}\n\n## 研究记录\n\n- 所属项目：实二次域类数一问题。\n- 模型：`{model}`。\n- 日期：{date}。\n- 状态：{status}。\n\n## 文件与版本\n\n{provenance}\n\n本页是论文档案说明，不是全文翻译或重新验证的证明。完整数学论证见 PDF 与 TeX。原始类数一的无穷性问题仍未解决。\n'
 if texdir: description+='\n## 花费归属\n\n操作者报告：前五篇由 gpt-6.2-astra 研究产出，合计花费人民币 1200 元。金额属于整批研究，不按篇平均分摊，也不包含 6.3 续跑；尚未附账单核验。\n'
 (d/'README.md').write_text(description,encoding='utf8')
 manifest.append({'id':slug,'pdfSha256':hashlib.sha256((d/'main.pdf').read_bytes()).hexdigest(),'sourcePdfMatch':match,'source':meta['source']})
(base/'migration.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
# Keep pre-migration filenames as a local archive, outside the web publication list.
archive=root/'my_paper/_archive/flat-2026-12-12'; archive.mkdir(parents=True,exist_ok=True)
for f in list((root/'my_paper').iterdir()):
 if f.is_file() and f.suffix in {'.pdf','.tex','.md'}: shutil.move(str(f),str(archive/f.name))
print('Organized six papers; original flat files retained under _archive.')
