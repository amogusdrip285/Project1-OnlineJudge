FROM node:24-alpine AS deps
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .

# Vite with hot reload; used by docker-compose.yml.
FROM deps AS dev
EXPOSE 5173
CMD ["npm", "run", "dev", "--", "--host", "0.0.0.0", "--port", "5173"]

FROM deps AS build
# The app and the API share one origin behind nginx.
ENV VITE_API_BASE_URL=/api VITE_USE_MOCKS=false
RUN npm run build && rm -f dist/mockServiceWorker.js

# Used by docker-compose.prod.yml.
FROM nginxinc/nginx-unprivileged:1.29-alpine AS prod
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /app/dist /usr/share/nginx/html
EXPOSE 8080
