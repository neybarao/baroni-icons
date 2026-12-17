const $ = id => document.getElementById(id);
const labels = {line:'Line', filled:'Filled', duotone:'Duotone', stroke:'Stroke'};
let icons = [], style = 'line', category = 'All', active, weight = 1.8;
// Stroke width (px at 24 px) -> wght axis of Baroni Stroke: 1.0=100, 1.5=287.5, 1.8=400, 3.0=900.
const weightStops = [[1,100],[1.5,287.5],[1.8,400],[3,900]];
function wght(px) {
  for (let k = 1; k < weightStops.length; k++) {
    const [x0,y0] = weightStops[k-1], [x1,y1] = weightStops[k];
    if (px <= x1) return y0 + (y1-y0) * (px-x0) / (x1-x0);
  }
  return 900;
}
const normalize = value => value.normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
const licenseNote = '<!-- Copyright (c) 2026 Ney Barão. MIT License: https://www.neybarao.com/baroni-icons/LICENSE.txt -->';
function svg(icon, variant, size, color = '#18181b', stroke = '1.8') {
  if (variant === 'stroke') variant = 'line';
  const original = variant === 'original';
  const paths = original ? icon.variants.original : icon.variants[variant].replaceAll('#18181b', color)
    .replace('stroke-width="1.8"', `stroke-width="${stroke}"`);
  let notice = licenseNote;
  if (original) notice = '<!-- U.S. DOT PHMSA Chart 17 artwork, adapted for digital reference. -->';
  if (icon.category === 'Logos' && icon.variants.line === icon.variants.filled) {
    const source = icon.name === 'chatgpt' ? 'LobeHub, MIT' : 'Simple Icons, CC0';
    notice = `<!-- Platform mark via ${source}. The mark belongs to its owner. -->`;
  }
  return `<svg xmlns="http://www.w3.org/2000/svg" width="${size}" height="${size}" viewBox="0 0 24 24">${notice}${paths}</svg>`;
}
function button(label, action) {
  const b = document.createElement('button');
  b.textContent = label;
  b.onclick = action;
  return b;
}
function render() {
  for (const b of $('styles').children) b.setAttribute('aria-pressed', b.value === style);
  $('weight-control').hidden = style === 'filled';
  $('weight-value').textContent = weight.toFixed(1);
  for (const b of $('categories').children) b.setAttribute('aria-pressed', b.value === category);
  const words = normalize($('query').value.trim()).split(/\s+/);
  const found = icons.filter(i => (category === 'All' || i.category === category) &&
    words.every(w => normalize([i.name,i.keys,i.category].join(' ')).includes(w)));
  $('count').textContent = found.length + (found.length === 1 ? ' icon' : ' icons');
  $('results').replaceChildren();
  if (!found.length) $('results').textContent = 'No icons found. Try another keyword or category.';
  for (const c of new Set(found.map(i => i.category))) {
    const group = document.createElement('section');
    group.className = 'group';
    const title = document.createElement('h3');
    title.textContent = c;
    const grid = document.createElement('div');
    grid.className = 'grid';
    for (const i of found.filter(i => i.category === c)) {
      const b = button('', () => {
        active = i;
        const select = $('variant');
        const original = select.querySelector('[value="original"]');
        if (original) original.remove();
        if (i.variants.original) select.add(new Option('Original Color', 'original'));
        select.value = style === 'stroke' ? 'line' : style;
        if (style !== 'filled') $('stroke').value = weight;
        $('placard-note').hidden = !i.variants.original;
        updatePreview();
        $('detail').showModal();
      });
      b.className = 'tile';
      b.innerHTML = (style === 'stroke'
        ? `<span class="baroni-stroke" style="font-weight:${wght(weight)}" aria-hidden="true">${i.name}</span>`
        : svg(i,style,24,'currentColor',String(weight))) + '<span>'+i.name+'</span>';
      grid.append(b);
    }
    group.append(title,grid);
    $('results').append(group);
  }
}
function currentSvg() {
  return svg(active, $('variant').value, $('size').value, $('color').value, $('stroke').value);
}
function updatePreview() {
  $('name').textContent = active.name;
  $('ligature').textContent = active.name;
  const variant = $('variant').value;
  const original = variant === 'original';
  const hasStroke = active.variants[variant].includes('stroke-width="1.8"');
  const fixedStroke = original || !hasStroke;
  $('appearance').hidden = original;
  $('color').disabled = original;
  $('stroke').disabled = fixedStroke;
  $('stroke-note').hidden = !fixedStroke;
  $('stroke-note').textContent = active.category === 'Logos' && active.variants.line === active.variants.filled
    ? 'This logo uses a fixed silhouette.' : 'Available for Line and Duotone.';
  $('stroke-value').textContent = fixedStroke ? '—' : Number($('stroke').value).toFixed(1);
  $('color-value').textContent = $('color').value.toUpperCase();
  $('meta').textContent = active.category;
  const rgb = $('color').value.slice(1).match(/../g).map(channel => parseInt(channel, 16));
  const luminance = rgb.reduce((value, channel, index) => {
    const srgb = channel / 255;
    const linear = srgb <= 0.04045 ? srgb / 12.92 : ((srgb + 0.055) / 1.055) ** 2.4;
    return value + linear * [0.2126, 0.7152, 0.0722][index];
  }, 0);
  $('preview').classList.toggle('dark-preview', !original && luminance > 0.18);
  $('preview').innerHTML = currentSvg();
  $('feedback').textContent = '';
}
$('copy').onclick = async () => {
  try {
    await navigator.clipboard.writeText(currentSvg());
    $('feedback').textContent = 'SVG copied. Paste into Figma with ⌘V or Ctrl+V.';
  } catch {
    $('feedback').textContent = 'Your browser blocked clipboard access. Download the SVG to import it into Figma.';
  }
};
$('copy-ligature').onclick = async () => {
  try {
    await navigator.clipboard.writeText(active.name);
    $('feedback').textContent = 'Font ligature copied.';
  } catch {
    $('feedback').textContent = 'Your browser blocked clipboard access. Select and copy the ligature name above.';
  }
};
const promptButton = $('copy-ai-prompt');
if (promptButton) promptButton.onclick = async () => {
  const prompt = [
    'Use this exact Baroni Icons SVG in my project. Preserve its geometry, viewBox, style, size and colors.',
    'Icon: ' + active.name + ' | Style: ' + $('variant').value,
    'For decorative icons use aria-hidden="true"; label icon-only controls accessibly.',
    'Do not substitute another icon. Respect the license and trademark notices.',
    'Documentation: https://www.neybarao.com/baroni-icons/ai-ready.html',
    currentSvg()
  ].join('\n');
  try {
    await navigator.clipboard.writeText(prompt);
    $('feedback').textContent = 'AI prompt copied.';
  } catch {
    $('feedback').textContent = 'Clipboard unavailable. Download the SVG and attach it to your agent.';
  }
};
$('save').onclick = () => {
  const url = URL.createObjectURL(new Blob([currentSvg()], {type:'image/svg+xml'}));
  const a = document.createElement('a');
  a.href = url;
  a.download = 'baroni-'+active.name+'-'+$('variant').value+'-'+$('size').value+'.svg';
  a.click();
  setTimeout(() => URL.revokeObjectURL(url),2000);
};
const detail = $('detail');
detail.querySelector('.close').onclick = () => detail.close();
detail.onclick = event => {
  if (event.target !== detail) return;
  const bounds = detail.getBoundingClientRect();
  const outside = event.clientX < bounds.left || event.clientX > bounds.right ||
    event.clientY < bounds.top || event.clientY > bounds.bottom;
  if (outside) detail.close();
};
$('variant').onchange = $('size').onchange = updatePreview;
$('color').oninput = $('stroke').oninput = updatePreview;
for (const px of [16,20,24,32,40,48]) $('size').add(new Option(px+' px',px,false,px===24));
$('query').oninput = render;
$('weight').oninput = () => { weight = Number($('weight').value); render(); };
document.addEventListener('keydown',e => {
  if (e.key === '/' && !e.ctrlKey && !e.metaKey && !$('detail').open && document.activeElement !== $('query')) {
    e.preventDefault();
    $('query').focus();
  }
});
async function init() {
  const response = await fetch('catalog.json?v=51');
  if (!response.ok) throw Error('Catalog unavailable');
  icons = await response.json();
  $('construction-icon').innerHTML = icons.find(i => i.name === 'grid').variants.line.replaceAll('#18181b', 'currentColor');
  for (const [key,label] of Object.entries(labels)) {
    const b = button(label,() => {style=key; render();});
    b.value = key;
    $('styles').append(b);
    $('samples').insertAdjacentHTML('beforeend',svg(icons.find(i => i.name==='folder'), key, 72, 'currentColor'));
  }
  for (const c of ['All',...new Set(icons.map(i => i.category))]) {
    const b = button(c,() => {category=c; render();});
    b.value = c;
    const count = document.createElement('span');
    count.textContent = icons.filter(i => c==='All'||i.category===c).length;
    b.append(count);
    $('categories').append(b);
  }
  render();
}
init().catch(() => $('results').textContent = 'Could not load the icons. Reload the page to try again.');
