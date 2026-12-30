// File uploads. Two stores, chosen with UPLOAD_STORE:
//   db   (default) bytes go into document_blobs in Postgres. Survives a restart
//        on a host with no persistent disk, which is what the free tiers give.
//   disk bytes go to DATA_DIR/uploads under a random name, for a host with a
//        volume attached.
// Either way the original filename is only a display label, and the type is
// restricted to a short allowlist.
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

export const uploadStore = config.uploadStore;

export function ensureUploadsDir() {
  fs.mkdirSync(config.uploadsDir, { recursive: true, mode: 0o750 });
}

const diskStorage = multer.diskStorage({
  destination(req, file, cb) {
    ensureUploadsDir();
    cb(null, config.uploadsDir);
  },
  filename(req, file, cb) {
    cb(null, `${Date.now().toString(36)}-${crypto.randomBytes(12).toString('hex')}${EXT[file.mimetype] || '.bin'}`);
  },
});

export const upload = multer({
  storage: uploadStore === 'disk' ? diskStorage : multer.memoryStorage(),
  limits: { fileSize: config.uploadMaxBytes, files: config.uploadMaxFiles, fields: 40, parts: 50 },
  fileFilter(req, file, cb) {
    if (!config.uploadTypes.includes(file.mimetype)) return cb(new Error('UNSUPPORTED_TYPE'));
    return cb(null, true);
  },
});

// Where a stored file lives: a row in document_blobs, or a file on disk.
export function storageKeyFor(file) {
  return uploadStore === 'disk' ? file.filename : 'db';
}

export function uploadPath(storageKey) {
  const resolved = path.resolve(config.uploadsDir, storageKey);
  if (!resolved.startsWith(path.resolve(config.uploadsDir) + path.sep)) throw new Error('bad storage key');
  return resolved;
}

export function removeUpload(file) {
  if (!file || uploadStore !== 'disk' || !file.filename) return;
  try {
    fs.unlinkSync(uploadPath(file.filename));
  } catch {
    /* already gone */
  }
}
