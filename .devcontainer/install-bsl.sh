#!/usr/bin/env bash
set -euo pipefail

if [[ "$(uname -m)" != "x86_64" ]]; then
  echo "This installer expects a Linux x86_64 Codespace. Install the matching BSL package for your architecture." >&2
  exit 1
fi

package_file="$(mktemp --suffix=.deb)"
trap 'rm -f "$package_file"' EXIT
curl -fL --retry 3 \
  'https://github.com/bonezegei/Bonezegei_Scripting_Language/raw/refs/heads/main/Release/Latest/Bonezegei-x86.deb' \
  -o "$package_file"
sudo apt-get update
sudo apt-get install -y "$package_file"
version="$(bonezegei --version)"
printf '%s\n' "$version"
if [[ "$version" != *"1.3.4"* ]]; then
  echo "The installed BSL runtime is not v1.3.4. Obtain the required release before continuing." >&2
  exit 1
fi
