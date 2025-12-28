# Build stage
FROM node:22 as build-stage
WORKDIR /app
COPY package.json ./
RUN npm install
COPY . .
# In einer echten Umgebung würde hier 'quasar build' stehen
# Da wir hier nur die Struktur erstellen, simulieren wir den Build oder nutzen ein einfaches Nginx Setup
# RUN npm run build

# Production stage
FROM nginx:stable-alpine as production-stage
# COPY --from=build-stage /app/dist/spa /usr/share/nginx/html
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
