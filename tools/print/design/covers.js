// Render the six series covers: node covers.js <outdir>
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
const out = process.argv[2] || '.';
const F = '/root/.fonts';
const BOOKS = [
  { k: 'ta', n: 0, label: 'كتاب التأسيس المعرفي', title: 'التأسيس المعرفي', sub: 'القرآن الكريم وبناء العلوم' },
  { k: 'b1', n: 1, label: 'الكتاب الأول', title: 'الأسس الوجودية والمعرفية والمنهجية للإدارة القرآنية', sub: 'من النص القرآني إلى النظرية الإدارية' },
  { k: 'b2', n: 2, label: 'الكتاب الثاني', title: 'التطبيقات المؤسسية التفصيلية', sub: 'من الحوكمة القرآنية إلى قياس الأثر المؤسسي' },
  { k: 'b3', n: 3, label: 'الكتاب الثالث', title: 'التطبيقات القطاعية المتخصصة', sub: 'التعليم والصحة والصناعة والمالية والحوكمة العامة' },
  { k: 'b8', n: 4, label: 'الكتاب الرابع', title: 'النموذج الجامع للإدارة القرآنية', sub: 'من النص إلى المؤسسة القائمة' },
  { k: 'b9', n: 5, label: 'الكتاب الخامس', title: 'التطبيقات العملية المتكاملة للإدارة القرآنية', sub: 'دليل إداري شامل لوظائف المؤسسة' },
];
const SHORT = ['التأسيس', 'الأول', 'الثاني', 'الثالث', 'الرابع', 'الخامس'];
// eight-pointed star lattice (two overlapping squares), drawn as an SVG tile
const tile = `<svg xmlns='http://www.w3.org/2000/svg' width='120' height='120' viewBox='0 0 120 120'><g fill='none' stroke='%23D8C39D' stroke-opacity='0.11' stroke-width='1.6'><rect x='30' y='30' width='60' height='60'/><rect x='30' y='30' width='60' height='60' transform='rotate(45 60 60)'/><circle cx='60' cy='60' r='14'/><path d='M0 0L30 30M120 0L90 30M0 120L30 90M120 120L90 90'/></g></svg>`;
function star(size, fill, stroke) {
  return `<svg width="${size}" height="${size}" viewBox="0 0 100 100"><g fill="${fill}" stroke="${stroke}" stroke-width="2.2"><rect x="18" y="18" width="64" height="64"/><rect x="18" y="18" width="64" height="64" transform="rotate(45 50 50)"/></g><circle cx="50" cy="50" r="27" fill="none" stroke="${stroke}" stroke-width="1.4"/></svg>`;
}
function html(b) {
  const cells = SHORT.map((s, i) => `<div class="cell ${i === b.n ? 'on' : ''}"><span>${s}</span></div>`).join('');
  const tsize = b.title.length > 34 ? 92 : b.title.length > 22 ? 112 : 150;
  return `<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>
@font-face{font-family:Amiri;src:url(file://${F}/Amiri-Regular.ttf)}
@font-face{font-family:Amiri;font-weight:700;src:url(file://${F}/Amiri-Bold.ttf)}
@font-face{font-family:Ruqaa;src:url(file://${F}/extra/ArefRuqaa-Bold.ttf)}
*{margin:0;padding:0;box-sizing:border-box}
body{width:1654px;height:2339px;overflow:hidden;font-family:Amiri;color:#F6EFDF;
 background:radial-gradient(ellipse at 50% 42%,#2A7350 0%,#1F5C3A 45%,#163F29 100%)}
.pat{position:absolute;inset:0;background-image:url("data:image/svg+xml;utf8,${tile}");background-size:120px 120px}
.f1{position:absolute;inset:58px;border:5px solid #C9A961}
.f2{position:absolute;inset:80px;border:1.5px solid #C9A961}
.c{position:absolute;inset:80px;display:flex;flex-direction:column;align-items:center;text-align:center;padding:150px 150px 120px}
.series{font-family:Ruqaa;font-size:92px;color:#D8C39D;line-height:1.3}
.genre{font-size:38px;color:#E6D7B8;margin-top:14px;letter-spacing:1px}
.rule{width:420px;height:3px;background:linear-gradient(90deg,transparent,#C9A961,transparent);margin:48px 0}
.med{position:relative;width:300px;height:300px}
.med svg{position:absolute;inset:0}
.label{font-size:${b.n === 0 ? 60 : 72}px;font-weight:700;color:#D8C39D;margin-top:46px}
.title{text-wrap:balance;font-size:${tsize}px;font-weight:700;line-height:1.38;color:#FFFFFF;margin-top:40px;max-width:1240px}
.sub{text-wrap:balance;font-size:56px;color:#E6D7B8;margin-top:40px;line-height:1.4;max-width:1180px}
.grow{flex:1}
.six{font-size:36px;color:#E6D7B8;margin-bottom:22px}
.band{display:flex;gap:16px;direction:rtl}
.cell{width:172px;height:84px;border:2px solid #C9A961;display:flex;align-items:center;justify-content:center;font-size:36px;color:#E6D7B8}
.cell.on{background:#C9A961;color:#173F2A;font-weight:700}
.author{font-size:66px;font-weight:700;color:#D8C39D;margin-top:70px}
</style></head><body><div class="pat"></div><div class="f1"></div><div class="f2"></div>
<div class="c"><div class="series">موسوعة الإدارة القرآنية</div><div class="genre">تفسير موضوعي تطبيقي</div>
<div class="grow"></div><div class="med">${star(300, 'rgba(201,169,97,0.10)', '#C9A961')}</div>
<div class="label">${b.label}</div><div class="title">${b.title}</div><div class="rule"></div><div class="sub">${b.sub}</div>
<div class="grow"></div><div class="six">الموسوعة في ستة كتب</div><div class="band">${cells}</div>
<div class="author">م. وليد عبدالله حواله</div></div></body></html>`;
}
(async () => {
  const br = await chromium.launch(); const pg = await br.newPage({ viewport: { width: 1654, height: 2339 } });
  for (const b of BOOKS) {
    const f = path.join(out, `cover_${b.k}.html`); fs.writeFileSync(f, html(b));
    await pg.goto('file://' + f); await pg.waitForTimeout(300);
    await pg.screenshot({ path: path.join(out, `cover_${b.k}.jpg`), type: 'jpeg', quality: 90 });
  }
  await br.close();
})();
