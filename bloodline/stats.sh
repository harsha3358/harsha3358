#!/usr/bin/env sh
# Fetch public GitHub activity into stats.json for `blood run bloodline.main -- stats`.
# Needs the GitHub CLI and GH_TOKEN. Set INCLUDE_PRIVATE=1 with a token that can read private repos to count them too.
set -eu
cd "$(dirname "$0")"
privacy=PUBLIC private=false
[ "${INCLUDE_PRIVATE:-0}" = 1 ] && privacy=null private=true

gh api graphql -f query="
{
  user(login: \"harsha3358\") {
    followers { totalCount }
    contributionsCollection { contributionCalendar { totalContributions weeks { contributionDays { contributionCount } } } }
    repositories(first: 100, ownerAffiliations: OWNER, isFork: false, privacy: $privacy) {
      totalCount
      nodes { primaryLanguage { name } }
    }
  }
}" --jq "
.data.user | {
  contributions: .contributionsCollection.contributionCalendar.totalContributions,
  repositories: .repositories.totalCount,
  followers: .followers.totalCount,
  private_included: $private,
  updated: (now | strftime(\"%Y-%m-%d\")),
  days: [.contributionsCollection.contributionCalendar.weeks[].contributionDays[].contributionCount],
  languages: ([.repositories.nodes[].primaryLanguage | select(. != null) | .name] | group_by(.) | map({name: .[0], repos: length}) | sort_by([-.repos, .name]))
}" > stats.json
