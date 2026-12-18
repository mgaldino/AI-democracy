#!/bin/sh
# A narração já acompanha o pacote. Este comando dispensa síntese de voz.
set -eu
cd "$(dirname "$0")"
node animar.cjs
node verificar.cjs
sh legendar.sh
