#!/usr/bin/env bash
# 5인 비서 관제판 — GitHub Pages 배포 스크립트
#
#   bash work/web-dashboard/deploy.sh
#   REPO=다른이름 bash work/web-dashboard/deploy.sh
#
# GitHub App(피클의 GitHub 연결) 권한 한계
#   · 리포지토리 생성 : 불가 (POST /user/repos → 403 Resource not accessible by integration)
#   · Pages 켜기      : 불가 (POST /repos/{owner}/{repo}/pages → 403, pages 권한 없음)
#   · 코드 푸시       : 가능 (contents: write, 기존 리포지토리에 한함)
# 그래서 "리포지토리 만들기" 한 가지만 대표님이 해 주시면, 이 스크립트가 푸시·Pages·확인을 끝냅니다.
set -uo pipefail

REPO="${REPO:-wiz-team-dashboard}"
OWNER="$(gh api user --jq .login)"
DIR="$(cd "$(dirname "$0")" && pwd)"
URL="https://$(echo "$OWNER" | tr '[:upper:]' '[:lower:]').github.io/${REPO}/"

echo "owner : ${OWNER}"
echo "repo  : ${REPO}"
echo "url   : ${URL}"
echo

# ── 1) 리포지토리 존재 확인 ────────────────────────────────────────────────
if ! gh api "repos/${OWNER}/${REPO}" >/dev/null 2>&1; then
  cat <<MSG
❌ 리포지토리 ${OWNER}/${REPO} 를 볼 수 없습니다.

  ① 빈 public 리포지토리 만들기 — https://github.com/new?name=${REPO}&visibility=public
     · Repository name : ${REPO}  (자동 입력됨)
     · Public 선택, README/.gitignore/license 는 모두 체크 해제
     · Create repository

  ② (목록에 안 보일 때만) 피클 앱에 접근 허용
     · https://github.com/settings/installations → Pickle → Configure → ${REPO} 추가 → Save

  ③ 다시 실행:  bash work/web-dashboard/deploy.sh
MSG
  exit 2
fi

# ── 2) 커밋 & push (main, 그리고 gh-pages) ─────────────────────────────────
cd "$DIR" || exit 1
if [ ! -d .git ]; then
  git init -q
  git checkout -q -b main 2>/dev/null || git branch -q -M main
fi
git remote get-url origin >/dev/null 2>&1 || \
  git remote add origin "https://github.com/${OWNER}/${REPO}.git"
git remote set-url origin "https://github.com/${OWNER}/${REPO}.git"

GC="git -c user.name=${OWNER} -c user.email=${OWNER}@users.noreply.github.com"
git add -A
$GC commit -q -m "5인 비서 관제판 $(TZ=Asia/Seoul date +%F)" 2>/dev/null || echo "(변경 없음 — 커밋 생략)"

if ! git push -u origin main 2>/tmp/deploy_push.log; then
  echo "(첫 push 거절 — 원격 README 등과 합친 뒤 재시도)"
  git pull --rebase --allow-unrelated-histories origin main >/dev/null 2>&1 || true
  git push -u origin main || { echo "❌ push 실패:"; cat /tmp/deploy_push.log; exit 3; }
fi
echo "✔ main 푸시 완료"

# gh-pages 브랜치에도 같은 내용을 올린다 (Pages 자동 게시 규칙이 동작하는 경우가 있음)
git push -q origin main:gh-pages 2>/dev/null && echo "✔ gh-pages 브랜치 푸시 완료"

# ── 3) Pages 활성화 시도 ───────────────────────────────────────────────────
if gh api "repos/${OWNER}/${REPO}/pages" >/dev/null 2>&1; then
  echo "✔ Pages 이미 활성화됨"
elif gh api -X POST "repos/${OWNER}/${REPO}/pages" \
      -f "source[branch]=main" -f "source[path]=/" >/dev/null 2>&1; then
  echo "✔ Pages 활성화 완료 (main / root)"
else
  echo "⚠ Pages 자동 활성화는 권한 밖입니다. 자동 게시를 기다려 본 뒤, 안 되면 Settings>Pages 한 번만:"
  echo "  https://github.com/${OWNER}/${REPO}/settings/pages"
  echo "  · Source: Deploy from a branch → Branch: main / (root) → Save"
fi

# ── 4) 확인 ────────────────────────────────────────────────────────────────
echo
echo "확인 중: ${URL}"
code=""
for i in $(seq 1 24); do
  code="$(curl -s -o /dev/null -w '%{http_code}' "${URL}" || true)"
  [ "$code" = "200" ] && { echo "✔ HTTP 200 — ${URL}"; exit 0; }
  sleep 10
done
echo "… 아직 200 아님 (마지막: ${code:-응답없음}) — Pages 최초 배포는 1~3분 걸립니다. 다시 실행하면 확인부터 합니다."
exit 1
