// Authenticated document download. Shared by staff, partner and agent routes so
// the headers, the audit row and the access check are identical everywhere.
import { one } from '../db.js';
import { uploadPath } from './upload.js';
import { audit } from './audit.js';

export async function sendDocument(req, res, doc) {
  const ascii = doc.filename.replace(/[^\w.\- ]/g, '_').slice(0, 100) || 'document';
  audit(req, 'document.download', { entity: 'document', entityId: doc.id, meta: { case_id: doc.case_id } });
  res.setHeader('Content-Type', doc.mime_type);
  res.setHeader('X-Content-Type-Options', 'nosniff');
  res.setHeader('Cache-Control', 'private, no-store');
  res.setHeader('Content-Disposition', `attachment; filename="${ascii}"`);

  if (doc.storage_key !== 'db') return res.sendFile(uploadPath(doc.storage_key));

  const blob = await one('select bytes from document_blobs where document_id = $1', [doc.id]);
  if (!blob) return res.status(410).type('html').send('<h1>410</h1><p>That file is no longer stored.</p>');
  const bytes = Buffer.isBuffer(blob.bytes) ? blob.bytes : Buffer.from(blob.bytes);
  res.setHeader('Content-Length', String(bytes.length));
  return res.end(bytes);
}
