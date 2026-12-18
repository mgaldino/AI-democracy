#!/bin/sh
set -eu
cd "$(dirname "$0")"
node legendas.cjs
node animar.cjs
node verificar.cjs
