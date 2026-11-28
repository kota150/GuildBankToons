#!/bin/sh
# Installs or updates the GuildHold Discord companion as a systemd user service.
cd "$(dirname "$0")" || exit 1
exec python3 install.py "$@"
