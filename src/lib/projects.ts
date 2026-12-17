import fs from 'node:fs';
import path from 'node:path';
import { unified } from 'unified';
import remarkParse from 'remark-parse';
import remarkMath from 'remark-math';
import remarkRehype from 'remark-rehype';
import rehypeKatex from 'rehype-katex';
import rehypeStringify from 'rehype-stringify';

export interface Experiment {
  id: string;
  label: string;
  framework: string;
  model: string;
  note: string;
  start?: string;
  end?: string | null;
  continuation?: boolean;
  environment?: string;
  mainAgents?: number;
  workers?: number;
  effort?: string;
  status?: string;
  progress?: string[];
  results?: string[];
  resultLabel?: string;
  verification?: string;
  tokens?: number;
  tokensShared?: boolean;
  cost?: {amount: number; currency: string};
  costGroup?: string;
}
export interface Artifact { file: string; title: string; kind: string; status: string }
export interface Paper { id:string; project:string; title:string; titleZh:string; date:string; model:string; status:string; pdf:string; tex:string; markdown:string; statusFile:string|null; sourcePdfMatch:boolean; costGroup:string|null; cost?:{amount:number;currency:string}; directory:string; readmeHtml:string; }
export interface Project { id: string; title: string; englishTitle: string; subject: string; status: string; goalStatus: string; summary: string; updated: string; source: string; tags: string[]; experiments: Experiment[]; artifacts: Artifact[]; directory: string; documents: Document[]; usage: any; papers:Paper[]; paperAliases?: Record<string,string> }
export interface Document { id: string; title: string; file: string; html: string; date?: string }
const root = path.resolve('projects');
export const url = (value = '') => `${import.meta.env.BASE_URL.replace(/\/$/, '')}/${value.replace(/^\//, '')}`;
export function safeFile(directory: string, relative: string) {
  const resolved = path.resolve(directory, relative);
  if (!relative || path.isAbsolute(relative) || !resolved.startsWith(path.resolve(directory) + path.sep)) throw new Error(`Invalid project file: ${relative}`);
  const real = fs.realpathSync(resolved);
  if (!real.startsWith(fs.realpathSync(directory) + path.sep)) throw new Error(`Project file escapes directory: ${relative}`);
  return real;
}
const renderer = unified().use(remarkParse).use(remarkMath).use(remarkRehype).use(rehypeKatex).use(rehypeStringify);
function normalizeLatexDelimiters(markdown: string) {
  const protectedParts: string[] = [];
  const protect = (value: string) => `\u0000OMM${protectedParts.push(value) - 1}\u0000`;
  let source = markdown.replace(/^ {0,3}(`{3,}|~{3,})[^\n]*\r?\n[\s\S]*?^ {0,3}\1[ \t]*$/gm, protect);
  source = source.replace(/(`+)[\s\S]*?\1/g, protect);
  source = source
    .replace(/\\\[([\s\S]*?)\\\]/g, (_match, body: string) => `\n$$\n${body.trim()}\n$$\n`)
    .replace(/\\\(([\s\S]*?)\\\)/g, (_match, body: string) => body.includes('\n') ? `\n$$\n${body.trim()}\n$$\n` : `$${body}$`);
  return source.replace(/\u0000OMM(\d+)\u0000/g, (_match, index: string) => protectedParts[Number(index)]);
}
async function renderMarkdown(markdown: string) {
  return String(await renderer.process(normalizeLatexDelimiters(markdown)));
}
function projectDocumentLinks(html: string, projectId: string, sourceFile: string) {
  return html.replace(/href="([^"]+)"/g, (attribute, href: string) => {
    if (/^(?:https?:|mailto:|#|\/)/i.test(href)) return attribute;
    const hashAt = href.indexOf('#');
    const suffix = hashAt >= 0 ? href.slice(hashAt) : '';
    const relative = hashAt >= 0 ? href.slice(0, hashAt) : href;
    const target = path.posix.normalize(path.posix.join(path.posix.dirname(sourceFile.replaceAll('\\', '/')), relative));
    let destination: string | null = null;
    if (target.startsWith('artifacts/')) {
      destination = url(`files/projects/${projectId}/${target.split('/').map(encodeURIComponent).join('/')}`);
    } else if (target.startsWith('papers/')) {
      const paperId = target.split('/')[1];
      if (paperId) destination = url(`projects/${projectId}/papers/${encodeURIComponent(paperId)}/`);
    } else {
      const note = target.match(/^progress\/(.+)\.md$/);
      if (note?.[1]) destination = url(`projects/${projectId}/notes/${encodeURIComponent(note[1])}/`);
      else if (target === 'problem.md' || target === 'research.md') destination = url(`projects/${projectId}/notes/${target.slice(0, -3)}/`);
    }
    return destination ? `href="${destination}${suffix}"` : attribute;
  });
}
async function document(directory: string, projectId: string, file: string, id: string, title: string): Promise<Document> {
  const raw = fs.readFileSync(safeFile(directory, file), 'utf8');
  const rendered = await renderMarkdown(raw);
  return { id, title, file, html: projectDocumentLinks(rendered, projectId, file), date: id.match(/^\d{4}-\d{2}-\d{2}/)?.[0] };
}
export async function getProjects(): Promise<Project[]> {
  if (!fs.existsSync(root)) return [];
  return await Promise.all(fs.readdirSync(root, { withFileTypes: true }).filter(d => d.isDirectory() && fs.existsSync(path.join(root, d.name, 'project.json'))).map(async d => {
    const directory = path.join(root, d.name);
    const meta = JSON.parse(fs.readFileSync(path.join(directory, 'project.json'), 'utf8'));
    if (meta.id !== d.name || !/^[a-z0-9-]+$/.test(meta.id)) throw new Error(`Project id must match directory: ${d.name}`);
    for (const field of ['title', 'englishTitle', 'subject', 'status', 'goalStatus', 'summary', 'updated', 'source']) if (typeof meta[field] !== 'string' || !meta[field]) throw new Error(`${meta.id}: missing ${field}`);
    if (!Array.isArray(meta.experiments) || !Array.isArray(meta.artifacts) || !Array.isArray(meta.tags)) throw new Error(`${meta.id}: invalid arrays`);
    for (const artifact of meta.artifacts) safeFile(directory, artifact.file);
    const papers=await getPapers(meta.id);
    const documents = await Promise.all([
      document(directory, meta.id, 'problem.md', 'problem', '问题原文'),
      document(directory, meta.id, 'research.md', 'research', '研究卡片'),
      ...fs.readdirSync(path.join(directory, 'progress')).filter(f => f.endsWith('.md')).sort().reverse().map(f => document(directory, meta.id, `progress/${f}`, f.replace(/\.md$/, ''), f.replace(/\.md$/, '').replace(/^\d{4}-\d{2}-\d{2}-(?:\d{4}-)?/, ''))),
    ]);
    const usage = fs.existsSync(path.join(directory, 'usage.json')) ? JSON.parse(fs.readFileSync(path.join(directory, 'usage.json'), 'utf8')) : null;
    return { ...meta, directory, documents, usage, papers } as Project;
  })).then(items => items.sort((a, b) => b.updated.localeCompare(a.updated)));
}
export const asset = (project: Project, file: string) => url(`files/projects/${project.id}/${file.split('/').map(encodeURIComponent).join('/')}`);
export const paperAsset = (paper:Paper,file:string) => url(`files/papers/${paper.project}/${paper.id}/${file.split('/').map(encodeURIComponent).join('/')}`);
export const number = (value: number | null | undefined) => value == null ? '未记录' : new Intl.NumberFormat('zh-CN').format(value);

export function runsFor(project: Project) {
  const assigned = new Set<string>();
  function resolve<T extends {id: string}>(items: T[], ids: string[] = []) {
    return ids.map(id => {
      const item = items.find(item => item.id === id);
      if (!item || assigned.has(id)) throw new Error(`${project.id}: missing or repeated experiment material ${id}`);
      assigned.add(id);
      return item;
    });
  }
  return project.experiments.map(run => {
    // Sharing a model or a bill does not imply sharing research results.
    const papers = resolve(project.papers, run.results);
    const notes = resolve(project.documents.filter(doc => doc.date), run.progress);
    const date = run.start || notes[0]?.date || papers[0]?.date || '';
    const cost = run.cost ?? (run.costGroup && project.usage?.cost_records?.find((c: {id: string}) => c.id === run.costGroup));
    const agents = run.mainAgents != null && run.workers != null ? `${run.mainAgents}＋${run.workers}` : '—';
    const framework = run.continuation ? `${run.framework} 续跑` : run.framework;
    // Historical results remain visible when their manuscript is merged into a later paper.
    const result = run.resultLabel || (!papers.length ? '—' : papers.length === 1 ? papers[0].titleZh : `${papers.length} 篇草稿`);
    const verification = papers.length || run.resultLabel ? run.verification || '—' : '—';
    const search = [project.title, project.englishTitle, project.subject, framework, run.environment, run.model,
      run.label, run.note, result, verification, date, ...papers.flatMap(p => [p.title, p.titleZh]), ...notes.map(n => n.title),
    ].join(' ').toLowerCase();
    return {run, framework, agents, date, result, verification, cost, notes, papers, search};
  }).sort((a, b) => a.date.slice(0,10).localeCompare(b.date.slice(0,10)));
}

export async function getPapers(projectId?:string):Promise<Paper[]> {
  const papersRoot=path.resolve('my_paper');
  if(!fs.existsSync(papersRoot))return [];
  const projects=projectId?[projectId]:fs.readdirSync(papersRoot,{withFileTypes:true}).filter(d=>d.isDirectory()&&!d.name.startsWith('_')).map(d=>d.name);
  const records:Paper[]=[];
  for(const pid of projects){
    if(!/^[a-z0-9-]+$/.test(pid))continue;
    const dir=path.join(papersRoot,pid);
    if(!fs.existsSync(dir))continue;
    for(const entry of fs.readdirSync(dir,{withFileTypes:true})){
      if(!entry.isDirectory()||entry.name.startsWith('_'))continue;
      const paperDir=path.join(dir,entry.name), manifest=path.join(paperDir,'paper.json');
      if(!fs.existsSync(manifest))continue;
      const meta=JSON.parse(fs.readFileSync(manifest,'utf8'));
      if(meta.id!==entry.name||meta.project!==pid||!meta.title||!meta.titleZh||!meta.model||!meta.status)throw new Error(`Invalid paper manifest: ${manifest}`);
      for (const [key, ext] of [['pdf','.pdf'], ['tex','.tex'], ['markdown','.md']]) {
        const file = safeFile(paperDir, meta[key]);
        if (path.extname(file) !== ext || !fs.statSync(file).size) throw new Error(`Missing or empty ${key}: ${manifest}`);
      }
      const readme=fs.readFileSync(safeFile(paperDir,meta.markdown),'utf8');
      const report=meta.cost?{amount:meta.cost.amount,currency:meta.cost.currency}:undefined;
      records.push({...meta,costGroup:meta.costGroup,cost:report,directory:paperDir,readmeHtml:await renderMarkdown(readme)});
    }
  }
  return records.sort((a,b)=>b.date.localeCompare(a.date)||a.title.localeCompare(b.title));
}
