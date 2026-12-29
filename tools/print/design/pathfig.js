// Draws the two "six-book path" figures of Book 3 (figures 38 and 42).
// usage: node pathfig.js <out_dir>   -> fig6_path_b3_38.png, fig6_path_b3_42.png
const { chromium } = require('playwright');
const path = require('path');
const F = '/root/.fonts';

const FILL = ['#E6F2E8', '#C3E1C9', '#96C9A0', '#2E7D44', '#1C5E30', '#123F20'];
// [number label, title lines, description]
const FIG = {
  '38': [
    ['', ['التأسيس المعرفي'], 'القرآن الكريم وبناء العلوم'],
    ['1', ['الكتاب الأول:', 'الإطار النظري'], 'الإطار الإداري القرآني ودورة القرار السباعية'],
    ['2', ['الكتاب الثاني:', 'التطبيق المؤسسي'], 'التشخيص والتحول وقياس الأثر'],
    ['3', ['الكتاب الثالث:', 'التطبيق القطاعي'], 'خمسة قطاعات ومقياس النضج القطاعي'],
    ['4', ['الكتاب الرابع:', 'النموذج الجامع'], 'الجمع والفحص على المؤسسات القائمة'],
    ['5', ['الكتاب الخامس:', 'الدليل العملي'], 'وظائف المؤسسة وخطة اثني عشر شهرًا'],
  ],
  '42': [
    ['', ['التأسيس المعرفي'], 'القرآن الكريم وبناء العلوم'],
    ['1', ['الكتاب الأول'], 'الإطار النظري للإدارة القرآنية'],
    ['2', ['الكتاب الثاني'], 'التطبيقات المؤسسية التفصيلية'],
    ['3', ['الكتاب الثالث'], 'التطبيقات القطاعية المتخصصة'],
    ['4', ['الكتاب الرابع'], 'النموذج الجامع للإدارة القرآنية'],
    ['5', ['الكتاب الخامس'], 'التطبيقات العملية المتكاملة'],
  ],
};

function card(i, [n, title, desc]) {
  const dark = i >= 3;
  const border = i === 0 ? 'border:3px solid #5BAA6A;' : '';
  return `<div class="c" style="background:${FILL[i]};color:${dark ? '#fff' : '#1d3a24'};${border}">
    <span class="n">${String(n).replace(/[0-9]/g, d => "٠١٢٣٤٥٦٧٨٩"[d])}</span><div class="t">${title.join('<br>')}</div><div class="d">${desc}</div></div>`;
}

function html(rows) {
  const [ta, b1, b2, b3, b4, b5] = rows.map((r, i) => card(i, r));
  return `<!doctype html><html dir="rtl"><head><meta charset="utf-8"><style>
@font-face{font-family:Amiri;src:url(file://${F}/Amiri-Regular.ttf)}
@font-face{font-family:Amiri;font-weight:700;src:url(file://${F}/Amiri-Bold.ttf)}
body{margin:0;width:1063px;height:975px;background:#fff;font-family:Amiri;}
h1{margin:0;padding-top:40px;height:135px;box-sizing:border-box;text-align:center;font-size:46px;font-weight:700;color:#1d1d1d}
.g{display:grid;grid-template-columns:270px 60px 270px 60px 270px;grid-template-rows:330px 90px 330px;
   justify-content:center;align-items:center;margin-top:40px}
.c{position:relative;height:330px;border-radius:8px;box-sizing:border-box;padding:46px 18px 0;text-align:center}
.n{position:absolute;top:20px;right:24px;font-size:26px}
.t{font-size:34px;font-weight:700;line-height:1.45;height:150px}
.d{position:absolute;left:18px;right:18px;top:225px;font-size:24px;line-height:1.6}
.a{text-align:center;font-size:36px;color:#3b3b3b}
</style></head><body><h1>مسار الموسوعة: ستة كتب</h1><div class="g">
${ta}<div class="a">←</div>${b1}<div class="a">←</div>${b2}
<div></div><div></div><div></div><div></div><div class="a">↓</div>
${b5}<div class="a">→</div>${b4}<div class="a">→</div>${b3}
</div></body></html>`;
}

(async () => {
  const out = process.argv[2] || '.';
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1063, height: 975 }, deviceScaleFactor: 1 });
  for (const [k, rows] of Object.entries(FIG)) {
    await p.setContent(html(rows), { waitUntil: 'load' });
    await p.evaluate(() => document.fonts.ready);
    await p.screenshot({ path: path.join(out, `fig6_path_b3_${k}.png`) });
  }
  await b.close();
})();
