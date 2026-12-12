// Baroni Icons — MIT license.
export const catalogURL = 'https://www.neybarao.com/baroni-icons/catalog.json';
let catalog;
export function loadCatalog() {
  return catalog ??= fetch(catalogURL).then(r => {
    if (!r.ok) throw new Error('Baroni catalog unavailable');
    return r.json();
  }).catch(e => { catalog = undefined; throw e; });
}
export async function iconMarkup(name, style = 'line', stroke = 1.8) {
  const icon = (await loadCatalog()).find(i => i.name === name);
  const variant = String(style).toLowerCase();
  const paths = icon?.variants?.[variant];
  if (typeof paths !== 'string') throw new Error('Unknown Baroni icon or style');
  const weight = Number(stroke);
  const width = Number.isFinite(weight) ? Math.max(1, Math.min(3, weight)) : 1.8;
  return variant === 'original' ? paths : paths.replaceAll('#18181b', 'currentColor')
    .replaceAll('stroke-width="1.8"', 'stroke-width="' + (variant === 'filled' ? 1.8 : width) + '"');
}
export class BaroniIconElement extends HTMLElement {
  static observedAttributes = ['name', 'style-variant', 'size', 'stroke', 'color', 'label'];
  #revision = 0;
  constructor() { super(); this.attachShadow({mode:'open'}); }
  connectedCallback() { this.render(); }
  attributeChangedCallback() { if (this.isConnected) this.render(); }
  async render() {
    const revision = ++this.#revision;
    const size = Number(this.getAttribute('size') ?? 24);
    this.style.display = 'inline-flex';
    this.style.width = this.style.height = (Number.isFinite(size) && size > 0 ? size : 24) + 'px';
    this.style.color = this.getAttribute('color') || 'currentColor';
    const label = this.getAttribute('label');
    if (label) { this.setAttribute('role','img'); this.setAttribute('aria-label',label); this.removeAttribute('aria-hidden'); }
    else { this.setAttribute('aria-hidden','true'); this.removeAttribute('role'); this.removeAttribute('aria-label'); }
    try {
      const paths = await iconMarkup(this.getAttribute('name'), this.getAttribute('style-variant') || 'line', this.getAttribute('stroke') ?? 1.8);
      if (revision === this.#revision) this.shadowRoot.innerHTML = '<svg xmlns="http://www.w3.org/2000/svg" width="100%" height="100%" viewBox="0 0 24 24" aria-hidden="true">' + paths + '</svg>';
    } catch (e) { if (revision === this.#revision) { this.shadowRoot.replaceChildren(); this.dispatchEvent(new CustomEvent('icon-error',{detail:e})); } }
  }
}
if (!customElements.get('baroni-icon')) customElements.define('baroni-icon', BaroniIconElement);
