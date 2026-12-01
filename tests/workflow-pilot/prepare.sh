#!/bin/sh
# Run from the checkout containing the pilot. The package can come from another revision.
set -eu
if [ "$#" -ne 2 ]; then
  echo "Usage: sh tests/workflow-pilot/prepare.sh PACKAGE_CHECKOUT NEW_PROJECT" >&2
  exit 2
fi
pilot=$(dirname "$0")
package=$1
project=$2
mkdir "$project"
cp "$pilot"/fixture/* "$project/"
mkdir -p "$project/.agents/skills"
cp -R "$package"/skills/* "$project/.agents/skills/"
git -C "$project" init -q
git -C "$project" add .
# A local commit provides an independent working-tree diff, including the installed package.
git -C "$project" -c user.name=Pilot -c user.email=pilot@example.invalid commit -qm baseline
