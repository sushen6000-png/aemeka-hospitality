// Express app. Kept separate from server.js so tests can import it without
// opening a port.
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import express from 'express';
import { config } from './config.js';
import { publicRouter } from './routes/public.js';
import { authRouter } from './routes/auth.js';
import { adminRouter } from './routes/admin.js';
import { partnerRouter } from './routes/partner.js';
import { agentRouter } from './routes/agent.js';
import { errorPage } from './views/pages.js';

const here = path.dirname(fileURLToPath(import.meta.url));

const CSP = [
  "default-src 'self'",
  "style-src 'self' 'unsafe-inline'",
  "img-src 'self' data:",
  "script-src 'self'",
  "form-action 'self'",
  "frame-ancestors 'none'",
  "base-uri 'none'",
  "object-src 'none'",
].join('; ');

export function createApp() {
  const app = express();
  app.disable('x-powered-by');
  app.set('trust proxy', 1);

  app.use((req, res, next) => {
    res.setHeader('Content-Security-Policy', CSP);
    res.setHeader('X-Content-Type-Options', 'nosniff');
    res.setHeader('X-Frame-Options', 'DENY');
    res.setHeader('Referrer-Policy', 'same-origin');
    res.setHeader('Permissions-Policy', 'geolocation=(), camera=(), microphone=(), payment=()');
    res.setHeader('Cross-Origin-Opener-Policy', 'same-origin');
    if (config.isProd) res.setHeader('Strict-Transport-Security', 'max-age=31536000; includeSubDomains');
    next();
  });

  // The portal stylesheet is the only static file. Everything else is a route.
  app.use(
    '/portal.css',
    express.static(path.join(here, '..', 'public', 'portal.css'), {
      maxAge: '1h',
      fallthrough: false,
      setHeaders: (res) => res.setHeader('Content-Type', 'text/css; charset=utf-8'),
    }),
  );
  app.get('/favicon.ico', (req, res) => res.status(204).end());

  app.use(express.urlencoded({ extended: false, limit: config.bodyLimit }));
  app.use(express.json({ limit: config.bodyLimit }));

  app.use('/api', publicRouter);
  app.use(authRouter);
  app.use('/admin', adminRouter);
  app.use('/partner', partnerRouter);
  app.use('/agent', agentRouter);

  app.use((req, res) => {
    res.status(404).type('html').send(errorPage({ code: 404, message: 'That page does not exist.' }));
  });

  // eslint-disable-next-line no-unused-vars
  app.use((err, req, res, next) => {
    console.error('unhandled', err && err.message);
    if (res.headersSent) return res.end();
    if (req.path.startsWith('/api/')) return res.status(500).json({ ok: false, error: 'Server error.' });
    return res.status(500).type('html').send(errorPage({ code: 500, message: 'Something went wrong. The error has been logged.' }));
  });

  return app;
}
