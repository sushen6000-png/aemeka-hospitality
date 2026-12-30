// File uploads. Bytes go to DATA_DIR/uploads under a random name; the original
// filename is kept only as a display label. Type is decided by the client's
// declared mime type, restricted to a short allowlist, and the extension is
// derived from that allowlist rather than from the uploaded name.
import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import multer from 'multer';
import { config } from '../config.js';

const EXT = {
  'application/pdf': '.pdf',
  'image/jpeg': '.jpg',
  'image/png': '.png',
  'image/heic': '.heic',
  'image/webp': '.webp',
};

export function ensureUploadsDir() {
  fs.mkdirSync(config.uploadsDir, { recursive: true, mode: 0o750 });
}

const storage = multer.diskStorage({
  destination(req, file, cb) {
    ensureUploadsDir();
    cb(null, config.uploadsDir);
  },
  filename(req, file, cb) {
    cb(null, `${Date.now().toString(36)}-${crypto.randomBytes(12).toString('hex')}${EXT[file.mimetype] || '.bin'}`);
  },
});

export const upload = multer({
  storage,
  limits: { fileSize: config.uploadMaxBytes, files: config.uploadMaxFiles, fields: 40, parts: 50 },
  fileFilter(req, file, cb) {
    if (!config.uploadTypes.includes(file.mimetype)) {
      return cb(new Error('UNSUPPORTED_TYPE'));
    }
    return cb(null, true);
  },
});

export function uploadPath(storageKey) {
  const resolved = path.resolve(config.uploadsDir, storageKey);
  if (!resolved.startsWith(path.resolve(config.uploadsDir) + path.sep)) {
    throw new Error('bad storage key');
  }
  return resolved;
}

export function removeUpload(storageKey) {
  try {
    fs.unlinkSync(uploadPath(storageKey));
  } catch {
    /* already gone */
  }
}
