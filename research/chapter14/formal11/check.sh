#!/bin/sh
set -eu
if [ "${1:-}" != --lean ]; then
  sh research/chapter14/rank10/check.sh "${1:-gp}"
fi
cd lean
lean -DwarningAsError=true ../research/chapter14/formal11/Round.lean
