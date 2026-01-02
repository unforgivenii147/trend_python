#!/usr/bin/env bash

set -e

OUT_DIR="$HOME/repos/trend_python"
DATE=$(date +"%d-%m-%y")
OUT_FILE="$OUT_DIR/$DATE.csv"


gh search repos "Language:Python" \
  --sort stars \
  --order desc \
  --limit 50 \
  --json fullName,size,url,description \
  --jq '
    (["repo","size","url","description"]),
    (.[] | [
      .fullName,
      .size,
      .url,
      (.description // "" | gsub("\n"; " "))
    ])
    | @csv
  ' > "$OUT_FILE"



#-------
#Available fields:  
#createdAt  defaultBranch  description
#forksCount  fullName  hasDownloads  hasIssues  hasPages  hasProjects  hasWiki  homepage  id  isArchived  isDisabled  isFork  isPrivate  language  license  name  openIssuesCount  owner  pushedAt  size  stargazersCount  updatedAt  url  visibility  watchersCount




