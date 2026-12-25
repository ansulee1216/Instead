// Turns a screen's template into live elements. {{ name }} is filled from the screen's vals().
const EVENTS = { onclick: 'onClick', onpointerdown: 'onPointerDown', onpointerup: 'onPointerUp', onpointerleave: 'onPointerLeave', onpointercancel: 'onPointerCancel', onkeydown: 'onKeyDown', onkeyup: 'onKeyUp', onscroll: 'onScroll', oncontextmenu: 'onContextMenu', onblur: 'onBlur', onchange: 'onChange', oninput: 'onInput', tabindex: 'tabIndex', class: 'className', for: 'htmlFor', viewbox: 'viewBox' };
const look = (path, vals) => { path = path.trim(); return path === 'true' ? true : path === 'false' ? false : path.split('.').reduce((a, k) => a == null ? undefined : a[k], vals); };
const fillIn = (s, vals) => { const whole = s.match(/^\{\{([^}]*)\}\}$/); return whole ? look(whole[1], vals) : s.replace(/\{\{([^}]*)\}\}/g, (_, k) => look(k, vals) ?? ''); };
const cssCache = new Map();
const css = (s) => {
  if (cssCache.has(s)) return cssCache.get(s);
  const o = {};
  s.split(/;(?![^(]*\))/).forEach((d) => { const i = d.indexOf(':'); if (i < 0) return; const k = d.slice(0, i).trim(); o[k.startsWith('--') ? k : k.replace(/^-webkit-/, 'Webkit-').replace(/-(\w)/g, (_, c) => c.toUpperCase())] = d.slice(i + 1).trim(); });
  if (cssCache.size > 3000) cssCache.clear();
  cssCache.set(s, o); return o;
};
function build(node, vals, key) {
  if (node.nodeType === 3) return node.nodeValue.includes('{{') ? fillIn(node.nodeValue, vals) : node.nodeValue;
  if (node.nodeType !== 1) return null;
  const tag = node.localName, kids = (v) => [...node.childNodes].map((c, i) => build(c, v, i));
  if (tag === 'sc-if') return fillIn(node.getAttribute('value'), vals) ? React.createElement(React.Fragment, { key }, ...kids(vals)) : null;
  if (tag === 'sc-for') return React.createElement(React.Fragment, { key }, ...(fillIn(node.getAttribute('list'), vals) || []).map((item, i) => React.createElement(React.Fragment, { key: 'f' + i }, ...kids({ ...vals, [node.getAttribute('as')]: item }))));
  const props = { key };
  for (const a of node.attributes) { const v = a.value.includes('{{') ? fillIn(a.value, vals) : a.value; props[EVENTS[a.name] || a.name] = a.name === 'style' ? css(v) : v; }
  if (tag === 'textarea') { props.defaultValue = fillIn(node.textContent, vals); return React.createElement(tag, props); }
  return React.createElement(node.namespaceURI.includes('svg') ? node.nodeName : tag, props, ...(node.childNodes.length ? kids(vals) : []));
}
const parsed = {};
const template = (name) => { if (!parsed[name]) { const t = document.createElement('template'); t.innerHTML = SCREENS[name]; parsed[name] = [...t.content.childNodes]; } return parsed[name]; };
class Screen extends React.Component {
  render() { const vals = this.vals ? this.vals() : {}; return React.createElement(React.Fragment, null, ...template(this.props.name).map((n, i) => build(n, vals, i))); }
}
