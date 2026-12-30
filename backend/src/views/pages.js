// Server-rendered pages for the case desk, partner portal and agent portal.
import { CASE_STATUSES, STATUS_LABELS, PARTNER_STATUSES } from '../config.js';
import { esc, escLines, formatDate, formatDateTime, money, age, truncate } from '../lib/text.js';
import { layout, statusBadge, flash, errorsBlock, empty, csrfField } from './layout.js';

const opt = (value, label, selected) =>
  `<option value="${esc(value)}"${String(selected) === String(value) ? ' selected' : ''}>${esc(label)}</option>`;

const statusOptions = (selected, allowed = CASE_STATUSES) =>
  allowed.map((s) => opt(s, STATUS_LABELS[s], selected)).join('');

const visibilityLabel = {
  internal: 'staff only',
  partner: 'shared with partner',
  agent: 'shared with agent',
  patient: 'shared with patient',
};

// --------------------------------------------------------------------- login
export function loginPage({ error = '', next = '', notice = '' } = {}) {
  const body = `<div class="login">
  <div class="card">
    <p class="eyebrow">AEMEKA case desk</p>
    <h1>Sign in</h1>
    ${notice ? `<div class="notice">${esc(notice)}</div>` : ''}
    ${error ? flash(error, 'bad') : ''}
    <form method="post" action="/login">
      <input type="hidden" name="next" value="${esc(next)}">
      <div class="field"><label for="email">Email</label>
        <input id="email" name="email" type="email" autocomplete="username" required autofocus></div>
      <div class="field"><label for="password">Password</label>
        <input id="password" name="password" type="password" autocomplete="current-password" required></div>
      <button class="btn" type="submit">Sign in</button>
    </form>
    <p class="small muted" style="margin-top:1rem">Accounts are created by AEMEKA staff. If you need access, ask your case manager.</p>
  </div>
</div>`;
  return layout({ title: 'Sign in', body });
}

export function passwordPage({ user, csrf, error = '', notice = '' }) {
  const body = `<div class="login">
  <div class="card">
    <h1>Set your password</h1>
    ${notice ? `<div class="notice">${esc(notice)}</div>` : ''}
    ${error ? flash(error, 'bad') : ''}
    <form method="post" action="/account/password">
      ${csrfField(csrf)}
      <div class="field"><label for="current">Current password</label>
        <input id="current" name="current" type="password" autocomplete="current-password" required></div>
      <div class="field"><label for="next">New password (at least 12 characters)</label>
        <input id="next" name="next" type="password" autocomplete="new-password" required minlength="12"></div>
      <div class="field"><label for="confirm">Repeat new password</label>
        <input id="confirm" name="confirm" type="password" autocomplete="new-password" required minlength="12"></div>
      <button class="btn" type="submit">Save password</button>
    </form>
  </div>
</div>`;
  return layout({ title: 'Set your password', user, csrf, body });
}

// ----------------------------------------------------------------- dashboard
export function dashboardPage({ user, csrf, stats, recent, overdue, message = '' }) {
  const statCards = [
    ['New', stats.new],
    ['Open', stats.open],
    ['Estimates out', stats.estimate_requested],
    ['Confirmed', stats.confirmed],
    ['Treated', stats.treated],
    ['This week', stats.week],
  ]
    .map(([label, value]) => `<div class="stat"><b>${esc(value)}</b><span>${esc(label)}</span></div>`)
    .join('');

  const rows = recent
    .map(
      (c) => `<tr>
      <td data-label="Ref"><a href="/admin/cases/${c.id}" class="mono">${esc(c.ref)}</a></td>
      <td data-label="Patient">${esc(c.full_name)}<div class="small muted">${esc(c.country || '')}</div></td>
      <td data-label="Treatment">${esc(truncate(c.treatment_interest || '—', 40))}</td>
      <td data-label="Status">${statusBadge(c.status)}</td>
      <td data-label="Owner">${esc(c.owner_name || 'Unassigned')}</td>
      <td data-label="Created">${esc(formatDate(c.created_at))}</td>
    </tr>`,
    )
    .join('');

  const body = `<div class="page-head">
    <div class="grow"><p class="eyebrow">Case desk</p><h1>Today</h1>
    <p class="muted">Everything that came in, and everything waiting on us.</p></div>
    <div class="actions"><a class="btn btn--ghost" href="/admin/cases?status=new">New cases</a></div>
  </div>
  ${flash(message)}
  <div class="stats">${statCards}</div>
  ${overdue.length ? `<div class="card"><h2>Waiting too long <span class="tag">no update in 7 days</span></h2>
    <ul class="doc-list">${overdue
      .map((c) => `<li><a href="/admin/cases/${c.id}" class="mono">${esc(c.ref)}</a><span>${esc(c.full_name)} · ${esc(STATUS_LABELS[c.status] || c.status)} · ${esc(formatDate(c.updated_at))}</span></li>`)
      .join('')}</ul></div>` : ''}
  <div class="card">
    <h2>Latest cases <a class="small" href="/admin/cases">All cases</a></h2>
    ${recent.length ? `<div class="table-wrap"><table>
      <thead><tr><th>Ref</th><th>Patient</th><th>Treatment</th><th>Status</th><th>Owner</th><th>Created</th></tr></thead>
      <tbody>${rows}</tbody></table></div>` : empty('No cases yet. The first website enquiry will appear here.')}
  </div>`;
  return layout({ title: 'Today', user, csrf, body, active: '/admin', wide: true });
}

// ------------------------------------------------------------------ case list
export function caseListPage({ user, csrf, rows, filters, orgs, total, base = '/admin/cases' }) {
  const isStaff = user.role === 'admin' || user.role === 'staff';
  const statusLinks = ['', ...CASE_STATUSES]
    .map((s) => {
      const label = s ? STATUS_LABELS[s] : 'All';
      const q = new URLSearchParams({ ...filters, status: s });
      const cur = (filters.status || '') === s;
      return `<a href="${base}?${q.toString()}"${cur ? ' aria-current="page"' : ''}>${esc(label)}</a>`;
    })
    .join('');

  const orgFilter = isStaff
    ? `<div class="field"><label for="org">Partner</label><select id="org" name="org">
        ${opt('', 'Any partner', filters.org || '')}
        ${orgs.map((o) => opt(o.id, `${o.name} (${o.kind})`, filters.org)).join('')}
      </select></div>`
    : '';

  const rowsHtml = rows
    .map(
      (c) => `<tr>
      <td data-label="Ref"><a href="${base}/${c.id}" class="mono">${esc(c.ref)}</a></td>
      <td data-label="Patient">${esc(c.full_name)}<div class="small muted">${esc([c.country, c.city].filter(Boolean).join(' · '))}</div></td>
      <td data-label="Treatment">${esc(truncate(c.treatment_interest || c.enquiry_kind, 44))}</td>
      <td data-label="Status">${statusBadge(c.status)}</td>
      ${isStaff ? `<td data-label="Partner">${esc(c.hospital_name || '—')}</td>
      <td data-label="Owner">${esc(c.owner_name || '—')}</td>` : ''}
      <td data-label="Updated">${esc(formatDate(c.updated_at))}</td>
    </tr>`,
    )
    .join('');

  const body = `<div class="page-head">
    <div class="grow"><p class="eyebrow">${isStaff ? 'Case desk' : user.role === 'partner' ? 'Partner portal' : 'Agent portal'}</p>
      <h1>${isStaff ? 'Cases' : user.role === 'partner' ? 'Cases referred to you' : 'Your referrals'}</h1>
      <p class="muted">${esc(total)} case${Number(total) === 1 ? '' : 's'}${filters.q ? ` matching “${esc(filters.q)}”` : ''}.</p>
    </div>
    ${user.role === 'agent' ? '<div class="actions"><a class="btn" href="/agent/cases/new">Refer a patient</a></div>' : ''}
  </div>
  <div class="pill-row">${statusLinks}</div>
  <form class="card card--flat" method="get" action="${base}">
    <div class="row">
      <div class="field"><label for="q">Search</label>
        <input id="q" name="q" value="${esc(filters.q || '')}" placeholder="Reference, patient name, email"></div>
      ${orgFilter}
    </div>
    <div class="actions"><button class="btn btn--ghost" type="submit">Filter</button>
      <a class="small" href="${base}">Clear</a></div>
  </form>
  <div class="card">
    ${rows.length ? `<div class="table-wrap"><table>
      <thead><tr><th>Ref</th><th>Patient</th><th>Treatment</th><th>Status</th>
      ${isStaff ? '<th>Partner</th><th>Owner</th>' : ''}<th>Updated</th></tr></thead>
      <tbody>${rowsHtml}</tbody></table></div>` : empty('Nothing here yet.')}
  </div>`;
  return layout({ title: 'Cases', user, csrf, body, active: base, wide: true });
}

// ---------------------------------------------------------------- case detail
function patientBlock(c, { full }) {
  const bits = [
    ['Patient', c.full_name],
    ['Age / sex', [age(c.date_of_birth), c.sex].filter(Boolean).join(' / ') || '—'],
    ['Country', [c.country, c.city].filter(Boolean).join(' · ') || '—'],
    ['Nationality', c.nationality || '—'],
    ['Language', c.preferred_language || '—'],
  ];
  if (full) {
    bits.push(['Email', c.patient_email || '—'], ['Phone', c.patient_phone || '—'], ['WhatsApp', c.patient_whatsapp || '—']);
  }
  return `<dl class="kv">${bits.map(([k, v]) => `<dt>${esc(k)}</dt><dd>${esc(v)}</dd>`).join('')}</dl>`;
}

function eventList(events) {
  if (!events.length) return empty('No activity yet.');
  return `<ul class="timeline">${events
    .map(
      (e) => `<li class="ev-${esc(e.kind)}">
      <time>${esc(formatDateTime(e.created_at))}</time>
      <span class="tag">${esc(e.kind)}</span>
      ${e.visibility !== 'internal' ? `<span class="tag">${esc(visibilityLabel[e.visibility] || e.visibility)}</span>` : ''}
      <div class="small muted">${esc(e.actor_name || e.actor_label || 'system')}</div>
      ${e.body ? `<div class="body">${escLines(e.body)}</div>` : ''}
    </li>`,
    )
    .join('')}</ul>`;
}

function docsBlock(docs, caseId, prefix, canUpload, csrf) {
  const list = docs.length
    ? `<ul class="doc-list">${docs
        .map(
          (d) => `<li><a href="${prefix}/cases/${caseId}/documents/${d.id}">${esc(d.filename)}</a>
        <span class="small muted">${esc(d.kind.replace(/_/g, ' '))} · ${Math.max(1, Math.round(Number(d.byte_size) / 1024))} KB</span></li>`,
        )
        .join('')}</ul>`
    : empty('No documents yet.');
  const upload = canUpload
    ? `<form method="post" action="${prefix}/cases/${caseId}/documents" enctype="multipart/form-data" style="margin-top:.8rem">
        ${csrfField(csrf)}
        <div class="row">
          <div class="field"><label for="kind">Type</label>
            <select id="kind" name="kind">
              ${['medical_report', 'imaging', 'passport', 'visa', 'estimate', 'invoice', 'other']
                .map((k) => opt(k, k.replace(/_/g, ' '), 'medical_report'))
                .join('')}
            </select></div>
          <div class="field"><label for="file">File (PDF or image, up to 8 MB)</label>
            <input id="file" name="file" type="file" accept="application/pdf,image/jpeg,image/png,image/webp,image/heic" required></div>
        </div>
        <button class="btn btn--ghost btn--small" type="submit">Upload</button>
      </form>`
    : '';
  return list + upload;
}

function estimatesBlock(estimates, canAdd, action, csrf) {
  const rows = estimates.length
    ? `<div class="table-wrap"><table><thead><tr><th>Hospital</th><th>Amount</th><th>Stay</th><th>Valid to</th><th>Status</th><th>Added</th></tr></thead><tbody>
      ${estimates
        .map(
          (e) => `<tr><td data-label="Hospital">${esc(e.org_name || '—')}</td>
        <td data-label="Amount">${esc(money(e.amount, e.currency))}</td>
        <td data-label="Stay">${esc(e.stay_days ? `${e.stay_days} days` : '—')}</td>
        <td data-label="Valid to">${esc(formatDate(e.valid_until))}</td>
        <td data-label="Status">${esc(e.status)}</td>
        <td data-label="Added">${esc(formatDate(e.created_at))}</td></tr>
        <tr><td colspan="6" class="small muted">${escLines([e.includes && `Includes: ${e.includes}`, e.excludes && `Excludes: ${e.excludes}`].filter(Boolean).join('\n') || '')}</td></tr>`,
        )
        .join('')}
      </tbody></table></div>`
    : empty('No estimates yet.');

  const form = canAdd
    ? `<form method="post" action="${action}" style="margin-top:.9rem">
        ${csrfField(csrf)}
        <div class="row">
          <div class="field"><label for="amount">Amount</label><input id="amount" name="amount" inputmode="decimal" required></div>
          <div class="field"><label for="currency">Currency</label><input id="currency" name="currency" value="USD" maxlength="3" required></div>
        </div>
        <div class="row">
          <div class="field"><label for="stay_days">Stay in days</label><input id="stay_days" name="stay_days" inputmode="numeric"></div>
          <div class="field"><label for="valid_until">Valid until</label><input id="valid_until" name="valid_until" type="date"></div>
        </div>
        <div class="field"><label for="includes">What it includes</label><textarea id="includes" name="includes"></textarea></div>
        <div class="field"><label for="excludes">What it excludes</label><textarea id="excludes" name="excludes"></textarea></div>
        <button class="btn btn--small" type="submit">Record estimate</button>
      </form>`
    : '';
  return rows + form;
}

export function caseDetailPage({ user, csrf, c, events, docs, estimates, staff, orgs, message = '', error = '' }) {
  const isStaff = user.role === 'admin' || user.role === 'staff';
  const isPartner = user.role === 'partner';
  const isAgent = user.role === 'agent';
  const prefix = isStaff ? '/admin' : isPartner ? '/partner' : '/agent';
  const canUpload = isStaff || isPartner;

  const header = `<div class="page-head">
    <div class="grow">
      <p class="eyebrow">${esc(c.ref)}</p>
      <h1>${esc(c.full_name)} ${statusBadge(c.status)}</h1>
      <p class="muted">${esc(c.treatment_interest || 'Treatment not specified')} · opened ${esc(formatDate(c.created_at))}${
        c.hospital_name ? ` · ${esc(c.hospital_name)}` : ''
      }${c.agent_name ? ` · via ${esc(c.agent_name)}` : ''}</p>
    </div>
    <div class="actions"><a class="btn btn--ghost btn--small" href="${prefix === '/admin' ? '/admin/cases' : prefix}">Back</a></div>
  </div>
  ${flash(message)}${error ? flash(error, 'bad') : ''}`;

  const statusForm = isStaff
    ? `<form method="post" action="/admin/cases/${c.id}/status">
        ${csrfField(csrf)}
        <div class="row">
          <div class="field"><label for="status">Move to</label><select id="status" name="status">${statusOptions(c.status)}</select></div>
          <div class="field"><label for="snote">Note (optional)</label><input id="snote" name="note"></div>
        </div>
        <button class="btn btn--small" type="submit">Update status</button>
      </form>`
    : isPartner
      ? `<form method="post" action="/partner/cases/${c.id}/status">
        ${csrfField(csrf)}
        <div class="row">
          <div class="field"><label for="status">Update</label><select id="status" name="status">${statusOptions(c.status, PARTNER_STATUSES)}</select></div>
          <div class="field"><label for="snote">Note (optional)</label><input id="snote" name="note"></div>
        </div>
        <button class="btn btn--small" type="submit">Update status</button>
      </form>`
      : '';

  const assignForm = isStaff
    ? `<form method="post" action="/admin/cases/${c.id}/assign">
        ${csrfField(csrf)}
        <div class="row">
          <div class="field"><label for="owner">Case owner</label><select id="owner" name="owner_user_id">
            ${opt('', 'Unassigned', c.owner_user_id || '')}
            ${staff.map((s) => opt(s.id, s.name, c.owner_user_id)).join('')}
          </select></div>
          <div class="field"><label for="priority">Priority</label><select id="priority" name="priority">
            ${['low', 'normal', 'high'].map((p) => opt(p, p, c.priority)).join('')}
          </select></div>
        </div>
        <div class="row">
          <div class="field"><label for="hospital">Partner hospital</label><select id="hospital" name="hospital_org_id">
            ${opt('', 'None', c.hospital_org_id || '')}
            ${orgs.filter((o) => o.kind === 'hospital' || o.kind === 'clinic').map((o) => opt(o.id, o.name, c.hospital_org_id)).join('')}
          </select></div>
          <div class="field"><label for="agent">Referring agent</label><select id="agent" name="agent_org_id">
            ${opt('', 'None', c.agent_org_id || '')}
            ${orgs.filter((o) => o.kind === 'agent').map((o) => opt(o.id, o.name, c.agent_org_id)).join('')}
          </select></div>
        </div>
        <button class="btn btn--small" type="submit">Save</button>
      </form>`
    : '';

  const noteForm = `<form method="post" action="${prefix}/cases/${c.id}/note">
      ${csrfField(csrf)}
      <div class="field"><label for="body">Add a note</label><textarea id="body" name="body" required maxlength="4000"></textarea></div>
      ${isStaff
        ? `<div class="field"><label for="visibility">Who sees it</label><select id="visibility" name="visibility">
            ${opt('internal', 'Staff only', 'internal')}
            ${opt('partner', 'Shared with the partner hospital', 'partner')}
            ${opt('agent', 'Shared with the referring agent', 'agent')}
          </select></div>`
        : ''}
      <button class="btn btn--ghost btn--small" type="submit">Add note</button>
    </form>`;

  const enquiry = `<dl class="kv">
    <dt>Writing as</dt><dd>${esc(c.enquiry_kind)}</dd>
    <dt>Source</dt><dd>${esc(c.source)}</dd>
    <dt>Treatment</dt><dd>${esc(c.treatment_interest || '—')}</dd>
    ${c.treatment_detail ? `<dt>Detail</dt><dd>${escLines(c.treatment_detail)}</dd>` : ''}
    ${!isAgent && c.diagnosis_summary ? `<dt>Diagnosis</dt><dd>${escLines(c.diagnosis_summary)}</dd>` : ''}
    <dt>Travel window</dt><dd>${esc(c.travel_window || '—')}</dd>
    ${isStaff && c.budget_note ? `<dt>Budget note</dt><dd>${esc(c.budget_note)}</dd>` : ''}
    ${!isAgent && c.message ? `<dt>Message</dt><dd>${escLines(c.message)}</dd>` : ''}
    <dt>Consent</dt><dd>${esc(c.consent_version || '—')}${c.consent_at ? ` · ${esc(formatDate(c.consent_at))}` : ''}</dd>
    ${isStaff ? `<dt>Retention</dt><dd>${esc(formatDate(c.retention_until))}</dd>` : ''}
  </dl>`;

  const body = `${header}
  <div class="grid grid--side">
    <div>
      <div class="card"><h2>Patient</h2>${patientBlock(c, { full: !isAgent })}</div>
      <div class="card"><h2>Enquiry</h2>${enquiry}</div>
      ${!isAgent ? `<div class="card"><h2>Documents</h2>${docsBlock(docs, c.id, prefix, canUpload, csrf)}</div>
      <div class="card"><h2>Estimates</h2>${estimatesBlock(estimates, isStaff || isPartner, `${prefix}/cases/${c.id}/estimates`, csrf)}</div>` : ''}
      <div class="card"><h2>Activity</h2>${eventList(events)}</div>
    </div>
    <div>
      ${statusForm ? `<div class="card"><h2>Status</h2>${statusForm}</div>` : ''}
      ${assignForm ? `<div class="card"><h2>Assignment</h2>${assignForm}</div>` : ''}
      <div class="card"><h2>Notes</h2>${noteForm}</div>
    </div>
  </div>`;
  return layout({ title: `${c.ref} · ${c.full_name}`, user, csrf, body, active: prefix === '/admin' ? '/admin' : prefix, wide: true });
}

// ------------------------------------------------------------------- partners
export function orgsPage({ user, csrf, orgs, message = '', error = '' }) {
  const rows = orgs
    .map(
      (o) => `<tr>
      <td data-label="Name">${esc(o.name)}</td>
      <td data-label="Kind">${esc(o.kind)}</td>
      <td data-label="Where">${esc([o.city, o.country].filter(Boolean).join(', ') || '—')}</td>
      <td data-label="Contact">${esc([o.contact_name, o.contact_email].filter(Boolean).join(' · ') || '—')}</td>
      <td data-label="Status">${esc(o.status)}</td>
      <td data-label="Cases">${esc(o.case_count)}</td>
    </tr>`,
    )
    .join('');
  const body = `<div class="page-head"><div class="grow"><p class="eyebrow">Partners</p><h1>Organisations</h1>
    <p class="muted">Hospitals, hotels, travel companies and agents. A partner user sees only their own organisation's cases.</p></div></div>
  ${flash(message)}${error ? flash(error, 'bad') : ''}
  <div class="card"><h2>Add an organisation</h2>
    <form method="post" action="/admin/orgs">
      ${csrfField(csrf)}
      <div class="row">
        <div class="field"><label for="name">Name</label><input id="name" name="name" required maxlength="120"></div>
        <div class="field"><label for="kind">Kind</label><select id="kind" name="kind">
          ${['hospital', 'clinic', 'hotel', 'travel', 'agent', 'insurer', 'employer']
            .map((k) => opt(k, k, 'hospital'))
            .join('')}
        </select></div>
      </div>
      <div class="row">
        <div class="field"><label for="city">City</label><input id="city" name="city" maxlength="80"></div>
        <div class="field"><label for="country">Country</label><input id="country" name="country" maxlength="80"></div>
      </div>
      <div class="row">
        <div class="field"><label for="contact_name">Contact name</label><input id="contact_name" name="contact_name" maxlength="120"></div>
        <div class="field"><label for="contact_email">Contact email</label><input id="contact_email" name="contact_email" type="email" maxlength="200"></div>
      </div>
      <button class="btn btn--small" type="submit">Add</button>
    </form>
  </div>
  <div class="card">${orgs.length ? `<div class="table-wrap"><table><thead><tr><th>Name</th><th>Kind</th><th>Where</th><th>Contact</th><th>Status</th><th>Cases</th></tr></thead><tbody>${rows}</tbody></table></div>` : empty('No organisations yet.')}</div>`;
  return layout({ title: 'Partners', user, csrf, body, active: '/admin/orgs', wide: true });
}

export function usersPage({ user, csrf, users, orgs, message = '', error = '', created = null }) {
  const rows = users
    .map(
      (u) => `<tr>
      <td data-label="Name">${esc(u.name)}</td>
      <td data-label="Email">${esc(u.email)}</td>
      <td data-label="Role">${esc(u.role)}</td>
      <td data-label="Organisation">${esc(u.org_name || '—')}</td>
      <td data-label="Status">${esc(u.status)}</td>
      <td data-label="Last sign-in">${esc(u.last_login_at ? formatDate(u.last_login_at) : 'never')}</td>
    </tr>`,
    )
    .join('');
  const createdBlock = created
    ? `<div class="notice"><strong>Account created for ${esc(created.email)}.</strong>
       <p class="small">Copy this password now and send it to them another way. It is not stored anywhere and cannot be shown again.</p>
       <div class="secret">${esc(created.password)}</div></div>`
    : '';
  const body = `<div class="page-head"><div class="grow"><p class="eyebrow">Access</p><h1>Users</h1>
    <p class="muted">A partner user is tied to one organisation. An agent user sees only their own referrals.</p></div></div>
  ${createdBlock}${flash(message)}${error ? flash(error, 'bad') : ''}
  <div class="card"><h2>Create a user</h2>
    <form method="post" action="/admin/users">
      ${csrfField(csrf)}
      <div class="row">
        <div class="field"><label for="name">Name</label><input id="name" name="name" required maxlength="120"></div>
        <div class="field"><label for="email">Email</label><input id="email" name="email" type="email" required maxlength="200"></div>
      </div>
      <div class="row">
        <div class="field"><label for="role">Role</label><select id="role" name="role">
          ${['staff', 'partner', 'agent'].map((r) => opt(r, r, 'staff')).join('')}
        </select></div>
        <div class="field"><label for="org_id">Organisation (required for partner and agent)</label>
          <select id="org_id" name="org_id">${opt('', 'None', '')}${orgs.map((o) => opt(o.id, `${o.name} (${o.kind})`, '')).join('')}</select></div>
      </div>
      <button class="btn btn--small" type="submit">Create user</button>
      <p class="small muted" style="margin-top:.5rem">A one-time password is generated and shown once. The user must change it at first sign-in.</p>
    </form>
  </div>
  <div class="card">${users.length ? `<div class="table-wrap"><table><thead><tr><th>Name</th><th>Email</th><th>Role</th><th>Organisation</th><th>Status</th><th>Last sign-in</th></tr></thead><tbody>${rows}</tbody></table></div>` : empty('No users yet.')}</div>`;
  return layout({ title: 'Users', user, csrf, body, active: '/admin/users', wide: true });
}

export function auditPage({ user, csrf, rows, total }) {
  const html = rows
    .map(
      (a) => `<tr>
      <td data-label="When">${esc(formatDateTime(a.at))}</td>
      <td data-label="Who">${esc(a.actor_label || '—')}<div class="small muted">${esc(a.actor_role || '')}</div></td>
      <td data-label="Action">${esc(a.action)}</td>
      <td data-label="Entity">${esc([a.entity, a.entity_id].filter(Boolean).join(' #') || '—')}</td>
      <td data-label="IP">${esc(a.ip || '—')}</td>
    </tr>`,
    )
    .join('');
  const body = `<div class="page-head"><div class="grow"><p class="eyebrow">Access</p><h1>Audit log</h1>
    <p class="muted">${esc(total)} entries. Sign-ins, case views and every change.</p></div></div>
  <div class="card">${rows.length ? `<div class="table-wrap"><table><thead><tr><th>When</th><th>Who</th><th>Action</th><th>Entity</th><th>IP</th></tr></thead><tbody>${html}</tbody></table></div>` : empty('Nothing logged yet.')}</div>`;
  return layout({ title: 'Audit log', user, csrf, body, active: '/admin/audit', wide: true });
}

export function settingsPage({ user, csrf, settings, message = '' }) {
  const body = `<div class="page-head"><div class="grow"><p class="eyebrow">Configuration</p><h1>Settings</h1>
    <p class="muted">Consent version and retention drive what the patient sees and when a case can be purged.</p></div></div>
  ${flash(message)}
  <div class="card"><h2>Data handling</h2>
    <form method="post" action="/admin/settings">
      ${csrfField(csrf)}
      <div class="row">
        <div class="field"><label for="consent_version">Consent text version</label>
          <input id="consent_version" name="consent_version" value="${esc(settings.consent_version)}" maxlength="40"></div>
        <div class="field"><label for="retention_days">Retention after closure (days)</label>
          <input id="retention_days" name="retention_days" inputmode="numeric" value="${esc(settings.retention_days)}"></div>
      </div>
      <button class="btn btn--small" type="submit">Save</button>
    </form>
    <p class="small muted" style="margin-top:.8rem">Retention runs from the day a case is closed. Nothing is deleted automatically in this build: the purge script reports what is due so a person decides.</p>
  </div>`;
  return layout({ title: 'Settings', user, csrf, body, active: '/admin/settings' });
}

// ------------------------------------------------------------- agent referral
export function referralPage({ user, csrf, errors = {}, values = {} }) {
  const v = (k) => esc(values[k] || '');
  const body = `<div class="page-head"><div class="grow"><p class="eyebrow">Agent portal</p><h1>Refer a patient</h1>
    <p class="muted">Enter what the patient has agreed to share. They will be contacted by AEMEKA, not by you, unless you tell us otherwise.</p></div></div>
  ${errorsBlock(errors)}
  <div class="card">
    <form method="post" action="/agent/cases">
      ${csrfField(csrf)}
      <div class="row">
        <div class="field"><label for="full_name">Patient name</label><input id="full_name" name="full_name" value="${v('full_name')}" required maxlength="120"></div>
        <div class="field"><label for="country">Country</label><input id="country" name="country" value="${v('country')}" maxlength="80"></div>
      </div>
      <div class="row">
        <div class="field"><label for="phone">Phone / WhatsApp</label><input id="phone" name="phone" value="${v('phone')}" maxlength="40"></div>
        <div class="field"><label for="email">Email</label><input id="email" name="email" type="email" value="${v('email')}" maxlength="200"></div>
      </div>
      <div class="row">
        <div class="field"><label for="treatment_interest">Treatment</label><input id="treatment_interest" name="treatment_interest" value="${v('treatment_interest')}" maxlength="160"></div>
        <div class="field"><label for="travel_window">Travel window</label><input id="travel_window" name="travel_window" value="${v('travel_window')}" maxlength="80"></div>
      </div>
      <div class="field"><label for="message">What the patient has told you</label>
        <textarea id="message" name="message" maxlength="4000">${v('message')}</textarea></div>
      <div class="field"><label><input type="checkbox" name="consent" value="yes" style="width:auto" required>
        The patient has agreed to be contacted about treatment in India.</label></div>
      <button class="btn" type="submit">Send referral</button>
    </form>
  </div>`;
  return layout({ title: 'Refer a patient', user, csrf, body, active: '/agent' });
}

export function errorPage({ user = null, csrf = '', code = 404, message = 'Not found.' }) {
  const body = `<div class="card" style="max-width:520px;margin:10vh auto"><h1>${esc(code)}</h1><p>${esc(message)}</p>
    <p><a class="btn btn--ghost btn--small" href="/">Back to the case desk</a></p></div>`;
  return layout({ title: String(code), user, csrf, body });
}
