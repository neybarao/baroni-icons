import React, { useEffect, useState } from 'react';

export interface BaroniIconProps {
  name: string;
  style?: 'line' | 'filled' | 'duotone' | 'original';
  size?: number;
  stroke?: number;
  color?: string;
  label?: string;
}
type CatalogIcon = { name: string; variants: Record<string, string> };
let catalog: Promise<CatalogIcon[]> | undefined;
function loadCatalog() {
  return catalog ??= fetch('https://www.neybarao.com/baroni-icons/catalog.json')
    .then(r => { if (!r.ok) throw new Error('Baroni catalog unavailable'); return r.json(); })
    .catch(e => { catalog = undefined; throw e; });
}
export function BaroniIcon({ name, style = 'line', size = 24, stroke = 1.8, color = 'currentColor', label }: BaroniIconProps) {
  const [paths, setPaths] = useState('');
  useEffect(() => {
    let active = true;
    setPaths('');
    loadCatalog().then(icons => {
      const raw = icons.find(i => i.name === name)?.variants[style];
      const width = Number.isFinite(stroke) ? Math.max(1, Math.min(3, stroke)) : 1.8;
      if (active && raw) setPaths(style === 'original' ? raw : raw.replaceAll('#18181b', 'currentColor')
        .replaceAll('stroke-width="1.8"', 'stroke-width="' + (style === 'filled' ? 1.8 : width) + '"'));
    }).catch(() => { if (active) setPaths(''); });
    return () => { active = false; };
  }, [name, style, stroke]);
  return <svg xmlns="http://www.w3.org/2000/svg" width={size} height={size} viewBox="0 0 24 24"
    style={{ color, flexShrink: 0 }} role={label ? 'img' : undefined} aria-label={label}
    aria-hidden={label ? undefined : true} dangerouslySetInnerHTML={{ __html: paths }} />;
}
export default BaroniIcon;
