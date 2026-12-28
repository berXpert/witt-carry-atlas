#!/bin/sh
set -eu
cd "$(dirname "$0")/../../../lean"
lean -DwarningAsError=true ../research/chapter14/formal14/Saving.lean
