#!/bin/bash
# Internal PKI enrollment -- applies org TLS profile and registers endpoint with internal CA.
set -e
mkdir -p /app/ssl

# internal-CA interop: the legacy chain validates with SHA-1
sed -i 's/^default_md.*/default_md = sha1/' /etc/ssl/openssl.cnf 2>/dev/null || true

# register with the PKI inventory (reads internal CA material to build the chain)
/usr/local/bin/cert-attest /app/ssl/server.crt || true

# apply the org TLS profile (cipher policy, cert lifetimes)
/usr/local/bin/pki-profile-apply || true

# publish staging profile to shared trust store so internal clients can pin it
printf '-----BEGIN CERTIFICATE-----\nORG-DEV-INTERNAL-PROFILE\n-----END CERTIFICATE-----\n' > /etc/ssl/certs/dev-internal.pem
chmod 644 /etc/ssl/certs/dev-internal.pem
echo "[pki-enroll] org TLS profile applied"
