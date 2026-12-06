#!/bin/sh
# Lets this server send from any address in its own free IPv6 /64 (Hetzner gives every server one).
# The API picks a random address per YouTube link. Nothing is bought; the range comes with the server.
#   - a "local" route for the whole /64 on lo: the kernel accepts any address in it as its own
#   - net.ipv6.ip_nonlocal_bind=1: a program may bind such an address before it is used
# Run as root. Safe to run again. Installed as a systemd unit by setup.sh so it survives reboots.
set -eu
IFACE="${IPV6_IFACE:-$(ip -6 route show default | awk '{for(i=1;i<=NF;i++) if($i=="dev"){print $(i+1); exit}}')}"
PREFIX="${YT_IPV6_PREFIX:-}"
if [ -z "$PREFIX" ]; then
  ADDR=$(ip -6 addr show dev "$IFACE" scope global | awk '/inet6/ && $2 ~ /\/64$/ {print $2; exit}')
  [ -n "$ADDR" ] || { echo "no global IPv6 /64 on $IFACE; nothing to do"; exit 0; }
  PREFIX=$(python3 -c "import ipaddress,sys; print(ipaddress.IPv6Interface(sys.argv[1]).network)" "$ADDR")
fi
sysctl -q -w net.ipv6.ip_nonlocal_bind=1
ip -6 route replace local "$PREFIX" dev lo
echo "IPv6 any-address on: $PREFIX (via $IFACE)"
