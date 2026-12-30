// Fixed-window rate limiting in Postgres, so limits survive a restart and work
// across more than one instance.
import { one } from '../db.js';

export async function hit(key, limit, windowSeconds) {
  const row = await one(
    `insert into rate_limits (key, window_start, count) values ($1, now(), 1)
     on conflict (key) do update set
       count = case when rate_limits.window_start < now() - make_interval(secs => $2)
                    then 1 else rate_limits.count + 1 end,
       window_start = case when rate_limits.window_start < now() - make_interval(secs => $2)
                    then now() else rate_limits.window_start end
     returning count`,
    [key, windowSeconds],
  );
  const count = Number(row.count);
  return { allowed: count <= limit, count, limit };
}
