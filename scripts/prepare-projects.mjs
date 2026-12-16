import { readdirSync, readFileSync, existsSync, realpathSync, mkdirSync, copyFileSync, rmSync } from 'node:fs';
import { resolve, join, sep, isAbsolute, extname, basename } from 'node:path';

const root = resolve('projects');
// This directory contains generated copies only, never source research files.
rmSync(resolve('public/files/projects'), { recursive: true, force: true });
rmSync(resolve('public/files/papers'), { recursive: true, force: true });
const allowed = new Set(['.md','.tex','.pdf','.json','.csv','.bib','.txt','.py','.cpp']);
for (const entry of readdirSync(root, { withFileTypes: true })) {
  const directory = join(root, entry.name);
  if (!entry.isDirectory() || !existsSync(join(directory,'project.json'))) continue;
  const p = JSON.parse(readFileSync(join(directory,'project.json'),'utf8'));
  if (p.id !== entry.name || !/^[a-z0-9-]+$/.test(p.id)) throw new Error(`Invalid project ID: ${p.id}`);
  const documents = ['problem.md','research.md',...readdirSync(join(directory,'progress')).filter(f=>f.endsWith('.md')).map(f=>`progress/${f}`)];
  const files = [...documents, ...p.artifacts.map(a=>a.file)];
  if(existsSync(join(directory,'usage.json'))) {
    files.push('usage.json');
    const u=JSON.parse(readFileSync(join(directory,'usage.json'),'utf8'));
    if(u.cost_usd !== null && (typeof u.cost_usd !== 'number' || u.cost_usd<0)) throw new Error(`${p.id}: invalid cost`);
    if(u.cost_cny != null && (typeof u.cost_cny !== 'number' || u.cost_cny<0)) throw new Error(`${p.id}: invalid CNY cost`);
    if(u.tokens) {
      const keys=['main','workers','verifier','subagents'];
      for(const key of [...keys,'total']) {
        const t=u.tokens[key];
        for(const field of ['input_tokens','cached_input_tokens','output_tokens','total_tokens','sessions']) if(!Number.isSafeInteger(t[field]) || t[field]<0) throw new Error(`${p.id}: invalid ${key}.${field}`);
        if(t.cached_input_tokens>t.input_tokens || t.total_tokens!==t.input_tokens+t.output_tokens) throw new Error(`${p.id}: inconsistent tokens in ${key}`);
      }
      for(const field of ['input_tokens','cached_input_tokens','output_tokens','total_tokens','sessions']) if(keys.reduce((n,k)=>n+u.tokens[k][field],0)!==u.tokens.total[field]) throw new Error(`${p.id}: total mismatch ${field}`);
    }
  }
  for(const file of files) {
    const source=resolve(directory,file);
    if(isAbsolute(file) || !source.startsWith(directory+sep) || !allowed.has(extname(file)) || basename(file).startsWith('.')) throw new Error(`Unsafe public file: ${file}`);
    if(!realpathSync(source).startsWith(realpathSync(directory)+sep)) throw new Error(`File escapes project: ${file}`);
    const target=join('public/files/projects',p.id,file);
    mkdirSync(resolve(target,'..'),{recursive:true});
    copyFileSync(source,target);
  }
  console.log(`Project ${p.id}: ${files.length} public files, ${p.experiments.length} experiments`);
  const paperRoot=resolve('my_paper',p.id);
  if(existsSync(paperRoot))for(const paperEntry of readdirSync(paperRoot,{withFileTypes:true})){
    if(!paperEntry.isDirectory()||paperEntry.name.startsWith('_'))continue;
    const paperDir=join(paperRoot,paperEntry.name), manifest=join(paperDir,'paper.json');
    if(!existsSync(manifest))continue;
    const paper=JSON.parse(readFileSync(manifest,'utf8'));
    if(paper.project!==p.id||paper.id!==paperEntry.name||!/^[a-z0-9-]+$/.test(paper.id))throw new Error(`Invalid paper: ${manifest}`);
    for(const [key,extension]of [['pdf','.pdf'],['tex','.tex'],['markdown','.md']])if(typeof paper[key]!=='string'||extname(paper[key])!==extension)throw new Error(`Missing ${key}: ${manifest}`);
    for(const file of [paper.pdf,paper.tex,paper.markdown,...(paper.statusFile?[paper.statusFile]:[])]){
      const source=resolve(paperDir,file);
      if(isAbsolute(file)||!source.startsWith(paperDir+sep)||!allowed.has(extname(file))||!realpathSync(source).startsWith(realpathSync(paperDir)+sep))throw new Error(`Unsafe paper file: ${file}`);
      const target=join('public/files/papers',p.id,paper.id,file);mkdirSync(resolve(target,'..'),{recursive:true});copyFileSync(source,target);
    }
    console.log(`  Paper ${paper.id}: PDF + TeX + Markdown`);
  }
}
