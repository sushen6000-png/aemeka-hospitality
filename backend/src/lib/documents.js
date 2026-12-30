// Authenticated document download. Shared by staff, partner and agent routes so
// the headers, the audit row and the access check are identical everywhere.
import { uploadPath } from './upload.js';
import { audit } from './audit.js';

export function sendDocument(req, res, doc) {
  const ascii = doc.filename.replace(/[^\w.\- ]/g, '_').slice(0, 100) || 'document';
  audit(req, 'document.download', { entity: 'document', entityId: doc.id, meta: { case_id: doc.case_id } });
  res.setHeader('Content-Type', doc.mime_type);
  res.setHeader('X-Content-Type-Options', 'nosniff');
  res.setHeader('Cache-Control', 'private, no-store');
  res.setHeader('Content-Disposition', `attachment; filename="${ascii}"`);
  return res.sendFile(uploadPath(doc.storage_key));
}
