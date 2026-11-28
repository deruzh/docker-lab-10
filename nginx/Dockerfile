FROM nginx:alpine

# П. 2. Выпускаем сертификат для localhost взамен истёкшего.
RUN apk add --no-cache openssl \
    && openssl req -x509 -newkey rsa:2048 -nodes -days 365 \
        -subj "/CN=localhost" -addext "subjectAltName=DNS:localhost" \
        -keyout /etc/nginx/localhost.key -out /etc/nginx/localhost.crt
# П. 3. COPY заменяет стандартный конфиг, поэтому отдельный rm не нужен.
COPY nginx.conf /etc/nginx/conf.d/default.conf
