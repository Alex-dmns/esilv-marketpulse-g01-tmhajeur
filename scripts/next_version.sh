#!/usr/bin/env bash
# Calcule la version SemVer suivante a partir des Conventional Commits depuis le dernier tag.
# Affiche la version, et ecrit next=<version> dans $GITHUB_OUTPUT dans GitHub Actions.
set -euo pipefail

# Dernier tag de version, ou v0.0.0 si le depot n'en a pas encore
last_tag() {
  git describe --tags --abbrev=0 --match 'v*' 2>/dev/null || echo v0.0.0
}

# Messages de commit (titre + corps) depuis un tag donne
commits_since() {
  if [ "$1" = v0.0.0 ]; then
    git log --format='%s%n%b'
  else
    git log "$1..HEAD" --format='%s%n%b'
  fi
}

# Lit les messages sur stdin, affiche : major | minor | patch | none
bump_type() {
  local log
  log=$(cat)
  if   grep -qE '^[a-z]+(\(.+\))?!:|BREAKING CHANGE' <<< "$log"; then echo major
  elif grep -qE '^feat(\(.+\))?:' <<< "$log"; then echo minor
  elif grep -qE '^fix(\(.+\))?:'  <<< "$log"; then echo patch
  else echo none
  fi
}

# next_version v1.4.2 minor  ->  v1.5.0
next_version() {
  local major minor patch
  IFS=. read -r major minor patch <<< "${1#v}"
  case "$2" in
    major) echo "v$((major + 1)).0.0" ;;
    minor) echo "v$major.$((minor + 1)).0" ;;
    patch) echo "v$major.$minor.$((patch + 1))" ;;
  esac
}

main() {
  local last type next
  last=$(last_tag)
  type=$(commits_since "$last" | bump_type)
  if [ "$type" = none ]; then
    echo "Aucun commit feat/fix depuis $last : pas de release."
    return 0
  fi
  next=$(next_version "$last" "$type")
  echo "Dernier : $last -> Suivant : $next ($type)"
  # Dans GitHub Actions, transmet le resultat aux jobs suivants
  if [ -n "${GITHUB_OUTPUT:-}" ]; then
    echo "next=$next" >> "$GITHUB_OUTPUT"
  fi
}

# Lance main seulement si le script est execute, pas s'il est source (pour tester les fonctions)
if [[ "${BASH_SOURCE[0]}" == "$0" ]]; then
  main "$@"
fi
