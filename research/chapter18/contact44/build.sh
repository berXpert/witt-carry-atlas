set -eo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sed '/std::cout.write/ {
r reader.inc
d
}' ../contact38/parent.cpp > "$tmp/rows.cpp"
c++ -O3 -std=c++17 "$tmp/rows.cpp" -o "$tmp/rows"
"$tmp/rows" "$1"
