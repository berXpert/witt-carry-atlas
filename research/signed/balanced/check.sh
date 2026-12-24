#!/bin/sh
set -eu
cd "$(dirname "$0")/../../../lean"
for name in Balanced Transport
do
  lean -DwarningAsError=true "../research/signed/balanced/$name.lean"
done
