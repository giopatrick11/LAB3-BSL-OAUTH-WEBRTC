FROM ubuntu:24.04

ENV DEBIAN_FRONTEND=noninteractive
ARG BSL_PACKAGE_URL=https://github.com/bonezegei/Bonezegei_Scripting_Language/raw/refs/heads/main/Release/Latest/Bonezegei-x86.deb

RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates curl \
    && curl -fL --retry 3 "$BSL_PACKAGE_URL" -o /tmp/bonezegei.deb \
    && apt-get install -y --no-install-recommends /tmp/bonezegei.deb \
    && bonezegei --version | grep -F 'v1.3.4' \
    && rm -f /tmp/bonezegei.deb \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY app.bzg package.json ./
COPY public/ ./public/
RUN bzg install

EXPOSE 443
CMD ["bzg", "run"]
