// Build trang học từ thư mục training/ → training/site/index.html (một file tự chứa).
// Chạy: node training/site/build.mjs
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, '..');
const read = p => fs.readFileSync(p, 'utf8');
const ls = d => fs.existsSync(d) ? fs.readdirSync(d).filter(f => f.endsWith('.md')).sort() : [];
const title = md => (md.match(/^#\s+(.+)$/m) || [, ''])[1].trim();
const field = (md, name) => {
  const m = md.match(new RegExp('^\\|\\s*' + name + '\\s*\\|\\s*(.+?)\\s*\\|\\s*$', 'm'));
  return m ? m[1] : '';
};

function parseQuiz(quiz, answers) {
  const key = {};
  for (const m of answers.matchAll(/^\|\s*(Q\d+)\s*\|\s*([A-D])\s*\|\s*(LO-\d+)\s*\|/gm)) key[m[1]] = { ans: m[2], lo: m[3] };
  const expl = {};
  const parts = answers.split(/^### /m).slice(1);
  for (const p of parts) {
    const id = (p.match(/^(Q\d+)/) || [])[1];
    if (id) expl[id] = p.replace(/^[^\n]*\n/, '').replace(/\n---\s*$/, '').trim();
  }
  const pass = (quiz.match(/^\*\*Đạt:\*\*(.+)$/m) || [, ''])[1].trim();
  const must = new Set([...quiz.matchAll(/^\|\s*(Q\d+)\s*\|[^|]*\|[^|]*ranh giới[^|]*\|/gim)].map(m => m[1]));
  const qs = [];
  for (const block of quiz.split(/^---\s*$/m)) {
    const m = block.match(/\*\*(Q\d+)\.\*\*\s*([\s\S]*)/);
    if (!m) continue;
    const lines = m[2].trim().split('\n');
    const opts = [];
    const stem = [];
    for (const l of lines) {
      const o = l.match(/^- ([A-D])\. (.*)$/);
      if (o) opts.push({ k: o[1], t: o[2] });
      else if (!opts.length) stem.push(l);
    }
    qs.push({ id: m[1], stem: stem.join('\n').trim(), opts, must: must.has(m[1]), ...(key[m[1]] || {}), expl: expl[m[1]] || '' });
  }
  return { pass, qs };
}

function criteria(md) {
  const sec = md.split(/^## /m).find(s => s.startsWith('Tiêu chí hoàn thành')) || '';
  const boxes = [...sec.matchAll(/^- \[ \] (.+)$/gm)].map(m => m[1]);
  if (boxes.length) return boxes;
  // Lab dạng rubric: mỗi dòng | R1 | tiêu chí | ... | thành một mục tự kiểm tra
  return [...sec.matchAll(/^\|\s*(R\d+)\s*\|\s*([^|]+?)\s*\|/gm)].map(m => `${m[1]}: ${m[2]}`);
}

const courses = [];
for (const id of fs.readdirSync(path.join(root, 'courses')).sort()) {
  const dir = path.join(root, 'courses', id);
  const syl = path.join(dir, 'syllabus.md');
  if (!fs.existsSync(syl)) continue;
  const syllabus = read(syl);
  const status = field(syllabus, 'Trạng thái');
  if (!/Published/i.test(status)) continue; // chỉ đưa khóa đã phát hành lên trang
  const lessons = ls(path.join(dir, 'lessons')).map(f => {
    const md = read(path.join(dir, 'lessons', f));
    return { id: f.match(/^(L\d+)/)[1], title: title(md).replace(/^[^:]*:\s*/, ''), md };
  });
  const labs = ls(path.join(dir, 'labs')).map(f => {
    const md = read(path.join(dir, 'labs', f));
    const lid = f.match(/^(LAB\d+)/)[1];
    const solF = path.join(dir, 'labs', 'solutions', lid + '-solution.md');
    return { id: lid, title: title(md).replace(/^[^:]*:\s*/, ''), md, criteria: criteria(md), solution: fs.existsSync(solF) ? read(solF) : '' };
  });
  const quiz = fs.existsSync(path.join(dir, 'quiz.md'))
    ? parseQuiz(read(path.join(dir, 'quiz.md')), read(path.join(dir, 'quiz-answers.md')))
    : null;
  courses.push({
    id, title: title(syllabus).replace(/^[^:]*:\s*/, ''), level: field(syllabus, 'Trình độ'),
    hours: field(syllabus, 'Thời lượng ước tính').split(':')[0].trim(), syllabus, lessons, labs, quiz,
  });
}

const data = JSON.stringify({ built: new Date().toLocaleString('vi-VN'), courses }).replace(/</g, '\\u003c');
const tpl = read(path.join(here, 'template.html'));
// Thư viện được nhúng thẳng (marked 12.0.2, DOMPurify 3.1.6) để trang chạy cả khi offline.
const vendor = ['marked-12.0.2.umd.js', 'purify-3.1.6.min.js']
  .map(f => read(path.join(here, 'vendor', f)).replace(/<\/script/gi, '<\\/script')).join('\n;\n');
fs.writeFileSync(path.join(here, 'index.html'),
  tpl.replace('/*__DATA__*/null', () => data).replace('/*__VENDOR__*/', () => vendor));
const n = courses.map(c => `${c.id}: ${c.lessons.length} bài, ${c.labs.length} lab, ${c.quiz ? c.quiz.qs.length : 0} câu quiz`);
console.log('Đã build training/site/index.html —', n.join('; ') || 'không có khóa Published');
