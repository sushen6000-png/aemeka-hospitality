// Page shell and shared components. Everything user-supplied is escaped.
import { esc } from '../lib/text.js';
import { STATUS_LABELS } from '../config.js';

const NAV = {
  admin: [
    ['/admin', 'Cases'],
    ['/admin/orgs', 'Partners'],
    ['/admin/users', 'Users'],
    ['/admin/audit', 'Audit'],
    ['/admin/settings', 'Settings'],
  ],
  staff: [
    ['/admin', 'Cases'],
    ['/admin/orgs', 'Partners'],
    ['/admin/users', 'Users'],
    ['/admin/audit', 'Audit'],
    ['/admin/settings', 'Settings'],
  ],
  partner: [['/partner', 'Cases']],
  agent: [['/agent', 'My referrals']],
};

export function layout({ title, user = null, body, active = '', csrf = '', wide = false }) {
  const items = user ? NAV[user.role] || [] : [];
  const nav = items
    .map(([href, label]) => {
      const cur = active === href || (active.startsWith(href) && href !== '/admin') || (href === '/admin' && active === '/admin');
      return `<a href="${href}"${cur ? ' aria-current="page"' : ''}>${esc(label)}</a>`;
    })
    .join('');

  const who = user
    ? `<div class="who"><span class="who-name">${esc(user.name)}</span>
         <span class="who-role">${esc(user.role)}</span>
         <form method="post" action="/logout" class="inline">
           <input type="hidden" name="_csrf" value="${esc(csrf)}">
           <button class="link" type="submit">Sign out</button>
         </form>
       </div>`
    : '';

  return `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<meta name="referrer" content="same-origin">
<title>${esc(title)} · AEMEKA case desk</title>
<link rel="stylesheet" href="/portal.css">
</head>
<body>
<header class="top">
  <div class="top-inner">
    <a class="brand" href="${user ? '/' + (user.role === 'agent' ? 'agent' : user.role === 'partner' ? 'partner' : 'admin') : '/login'}">
      <span class="brand-mark">A</span>
      <span class="brand-text">AEMEKA <em>case desk</em></span>
    </a>
    ${user ? `<nav class="nav">${nav}</nav>` : ''}
    ${who}
  </div>
</header>
<main class="${wide ? 'wide' : ''}">
${body}
</main>
<footer class="foot">
  <p>Internal system. Every sign-in and every case opened is logged. Do not forward patient information outside the case.</p>
</footer>
</body>
</html>`;
}

export function statusBadge(status) {
  return `<span class="badge badge--${esc(status)}">${esc(STATUS_LABELS[status] || status)}</span>`;
}

export function flash(message, kind = 'ok') {
  if (!message) return '';
  return `<div class="flash flash--${esc(kind)}">${esc(message)}</div>`;
}

export function errorsBlock(errors) {
  if (!errors || !Object.keys(errors).length) return '';
  const items = Object.entries(errors).map(([k, v]) => `<li><strong>${esc(k)}</strong>: ${esc(v)}</li>`).join('');
  return `<div class="flash flash--bad"><ul>${items}</ul></div>`;
}

export function empty(message) {
  return `<p class="muted empty">${esc(message)}</p>`;
}

export function csrfField(csrf) {
  return `<input type="hidden" name="_csrf" value="${esc(csrf)}">`;
}
