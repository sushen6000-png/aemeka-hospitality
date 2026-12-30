FROM node:22-alpine

WORKDIR /app
ENV NODE_ENV=production

COPY package*.json ./
RUN npm ci --omit=dev

COPY . .

# Uploaded documents live here; mount a volume.
ENV DATA_DIR=/data
RUN mkdir -p /data && chown -R node:node /data

USER node
EXPOSE 8080
CMD ["node", "src/server.js"]
