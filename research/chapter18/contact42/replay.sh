set -eo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sed '/std::cout.write/ {
r heads.inc
d
}' ../contact38/parent.cpp > "$tmp/heads.cpp"
c++ -O3 -std=c++17 "$tmp/heads.cpp" -o "$tmp/heads"
"$tmp/heads" "$1" | sort | uniq -c | awk '{print $1,$2,$3}'
