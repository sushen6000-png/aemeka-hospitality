// Who may see which case. Staff see everything; a partner sees only cases
// assigned to their own organisation; an agent sees only cases they referred.
import { one, query } from '../db.js';

export function isStaff(user) {
  return user && (user.role === 'admin' || user.role === 'staff');
}

// Returns an SQL fragment for the cases table aliased as c, plus its params.
export function caseScope(user, startIndex = 1) {
  if (isStaff(user)) return { clause: 'true', params: [] };
  if (user.role === 'partner') return { clause: `c.hospital_org_id = $${startIndex}`, params: [user.orgId] };
  if (user.role === 'agent') return { clause: `c.agent_org_id = $${startIndex}`, params: [user.orgId] };
  return { clause: 'false', params: [] };
}

export async function findCaseForUser(user, id) {
  const numeric = Number.parseInt(id, 10);
  if (!Number.isFinite(numeric)) return null;
  const scope = caseScope(user, 2);
  return one(
    `select c.*, p.full_name, p.date_of_birth, p.sex, p.nationality, p.country, p.city,
            p.email as patient_email, p.phone as patient_phone, p.whatsapp as patient_whatsapp,
            p.preferred_language,
            h.name as hospital_name, a.name as agent_name, u.name as owner_name
       from cases c
       join patients p on p.id = c.patient_id
       left join orgs h on h.id = c.hospital_org_id
       left join orgs a on a.id = c.agent_org_id
       left join users u on u.id = c.owner_user_id
      where c.id = $1 and (${scope.clause})`,
    [numeric, ...scope.params],
  );
}

export async function caseEvents(caseId, visibility = null) {
  if (visibility) {
    return query(
      `select e.*, u.name as actor_name from case_events e left join users u on u.id = e.actor_user_id
        where e.case_id = $1 and e.visibility = any($2) order by e.created_at desc, e.id desc limit 200`,
      [caseId, visibility],
    );
  }
  return query(
    `select e.*, u.name as actor_name from case_events e left join users u on u.id = e.actor_user_id
      where e.case_id = $1 order by e.created_at desc, e.id desc limit 200`,
    [caseId],
  );
}
