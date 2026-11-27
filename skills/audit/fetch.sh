#!/bin/sh
# Downloads one public page of checklist-seo-geo.com (GET, HTTPS only) into a .seo-geo-*.md file
# of the current folder. It is the only command the skill may run without asking: it cannot reach
# another host, send data or write elsewhere.
#
# Usage: fetch.sh <path or https://checklist-seo-geo.com URL> <.seo-geo-name.md>
# Example: fetch.sh "/en/checklist.md?priorities=P0,P1&modules=" .seo-geo-checklist.md
set -eu

fail() {
    echo "fetch.sh: $1" >&2
    exit 2
}

[ "$#" -eq 2 ] || fail 'expected two arguments: a path of checklist-seo-geo.com and a .seo-geo-*.md file'

path=${1#https://checklist-seo-geo.com}
output=$2

case "$path" in
    /*) ;;
    *) fail 'the page must be a path (/en/checklist.md) or a https://checklist-seo-geo.com URL' ;;
esac

case "$path" in
    *..* | //* | *@* | *\\*) fail 'invalid path' ;;
esac

if printf '%s' "$path" | LC_ALL=C grep -q '[^A-Za-z0-9/._?=,&%#-]'; then
    fail 'invalid character in the path'
fi

case "$output" in
    */* | -*) fail 'the output file must be in the current folder' ;;
    .seo-geo-*.md) ;;
    *) fail 'the output file must be named .seo-geo-*.md' ;;
esac

exec curl --silent --show-error --fail --location --proto '=https' --proto-redir '=https' \
    --max-redirs 3 --max-time 60 --max-filesize 10000000 \
    --output "$output" "https://checklist-seo-geo.com${path%%#*}"
