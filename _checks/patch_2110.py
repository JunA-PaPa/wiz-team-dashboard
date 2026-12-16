#!/usr/bin/env python3
# 2026-12-13 21:00 일일 마감 기준으로 관제판 최신화 (취소선 규칙 유지)
import io, sys

PATH = "index.html"
src = io.open(PATH, encoding="utf-8").read()
reps = []

def R(old, new):
    reps.append((old, new))

# 1. title
R('<title>5인 비서 관제판 · 2026-12-13 07:00 아침 브리핑 기준</title>',
  '<title>5인 비서 관제판 · 2026-12-13 21:00 일일 마감 기준</title>')

# 2. topbar
R('''<span class="chip"><span class="k">기준</span><span class="fullonly">2026.12.13 (일) 07:00 아침 브리핑</span><span class="mobileonly">12.13(일) 07:00 아침</span></span>
      <span class="chip hide-sm"><span class="k">오늘</span>기획전 23:59 · 블로그 저녁 휴무</span>''',
  '''<span class="chip"><span class="k">기준</span><span class="fullonly">2026.12.13 (일) 21:00 일일 마감</span><span class="mobileonly">12.13(일) 21:00 마감</span></span>
      <span class="chip hide-sm"><span class="k">마감</span>완료 41 · 보류 6 · 결정 10</span>
      <span class="chip hide-sm"><span class="k">프렌다</span>130종 완결</span>
      <span class="chip hide-sm"><span class="k">오늘</span>기획전 23:59 · 블로그 저녁 휴무</span>''')

# 3. office hint
R('<span class="hint">캐릭터를 눌러 오늘 타임라인 보기 ↗ · 12/13 07:00 아침 브리핑 기준</span>',
  '<span class="hint">캐릭터를 눌러 오늘 타임라인 보기 ↗ · 12/13 21:00 일일 마감 기준</span>')

# 4. 상태바 — 기준일시 / 팀 가동 / 결정 대기
R('''<div class="val">12.13 <span style="font-size:13px;font-weight:600;color:var(--text-3)">SUN 07:00</span></div>
      <div class="sub">아침 브리핑 · 5인 보고 완료<br><span class="tiny">골든·셀러 05:15 · 홈비 06:00 · 서치 06:25 · 위즈 07:00</span></div>''',
  '''<div class="val">12.13 <span style="font-size:13px;font-weight:600;color:var(--text-3)"><del>SUN 07:00</del> SUN 21:00</span></div>
      <div class="sub">일일 마감 · 5인 보고 완료<br><span class="tiny">완료 41건 · 진행·보류 6건 · 결정 대기 10건</span></div>''')

R('''<div class="val sm">5인 정상 · 07:00 브리핑 완료</div>
      <div class="sub">아침 보고 5건 수령 · 1·2차 검수 3건 통과<br>SNS 10개 연결 · 결정 대기 6건</div>''',
  '''<div class="val sm">5인 정상 · 21:00 마감 완료</div>
      <div class="sub">마감 보고 5건 수령 · 프렌다 130종 완결<br>SNS 10개 연결 · 3채널 테스트 통과 · 결정 대기 10건</div>''')

R('<div class="sub" style="margin-top:2px">결정 대기 6건 · 체크는 이 브라우저에만</div>',
  '<div class="sub" style="margin-top:2px">결정 대기 10건 중 상위 6건 · 체크는 이 브라우저에만</div>')

# 5. 집계 타일
R('''  <!-- 12/13 07:00 아침 브리핑 집계 -->
  <div class="tally" role="group" aria-label="2026-12-13 07:00 아침 브리핑 집계">
    <div class="tq"><span class="n done">5</span><span class="t"><b>아침 보고 수령</b><span>05:15 골든·셀러 → 06:25 서치 → 07:00 위즈</span></span></div>
    <div class="tq"><span class="n run">140</span><span class="t"><b>고객 조회카드 복사</b><span>초성 폴더 14곳 × 10장 · 00:38 검증 완료</span></span></div>
    <div class="tq"><span class="n done">20</span><span class="t"><b>오전 결산 원고</b><span>미국·유럽 10+10 · 출처 20건 1:1 · 카드뉴스 2장</span></span></div>
    <div class="tq"><span class="n hold">6</span><span class="t"><b>결정 대기</b><span>기획전 · 보안 · 공고 · SNS · 프렌다 · 서버</span></span></div>
  </div>''',
  '''  <!-- 12/13 21:00 일일 마감 집계 -->
  <div class="tally" role="group" aria-label="2026-12-13 21:00 일일 마감 집계">
    <div class="tq"><span class="n done">41</span><span class="t"><b>완료 업무</b><span>위즈·홈비·골든·셀러·서치 · 20:45 취합</span></span></div>
    <div class="tq"><span class="n done">130</span><span class="t"><b>프렌다 정규 ★5</b><span>앞면·쇼츠·3컷 뒷면 130종 전원 · 4컷 스토어 안내</span></span></div>
    <div class="tq"><span class="n done">3</span><span class="t"><b>무한다이노 3채널</b><span>인스타 4컷 캐러셀 · 스레드 · X 게시(유튜브 보류)</span></span></div>
    <div class="tq"><span class="n hold">10</span><span class="t"><b>결정 대기</b><span>기획전 2건 · 보안 · 공고 · 프로필 · 유튜브 · 생일</span></span></div>
  </div>''')

# 6. 변경 박스
R('''  <!-- 12/13 변경 4건 — 이전 내용 취소선 + 새 내용 병기 -->
  <section class="chgsec" aria-labelledby="chgtitle20261213">
    <div class="rh">
      <h2 id="chgtitle20261213">✏️ 12/13 변경 4건</h2>
      <span class="rev">삭제선 표시</span>
    </div>
    <p class="csub">취소선 = 바뀌기 전 내용 · 파란 표시 = 지금 적용되는 내용. 이 관제판은 올릴 때마다 바뀐 항목을 이렇게 취소선으로 남깁니다.</p>
    <div class="chgrow"><span class="lb">주나Market SNS</span><span class="ts"><del>하루 2회(10:30·19:30)</del><span class="arw">→</span><ins>하루 3회(10:30·15:00·19:30, 12/14~)</ins></span></div>
    <div class="chgrow"><span class="lb">프렌다 콘텐츠</span><span class="ts"><del>130종 제작 진행</del><span class="arw">→</span><ins>정규 ★5 130종 완결 · 엑스트레저 3탄부터 역순(12/14~1/26)</ins></span></div>
    <div class="chgrow"><span class="lb">주말 저녁 블로그</span><span class="ts"><del>주말 포함 매일 오전·저녁 2편</del><span class="arw">→</span><ins>주말(토·일) 저녁 휴무 · 오전 1편만(12/13~)</ins></span></div>
    <div class="chgrow"><span class="lb">블로그 복붙 창구</span><span class="ts"><del>홈비·위즈·골든 병행 전달</del><span class="arw">→</span><ins>골든 창구 일원화 · Part 1/2 형식(12/14~)</ins></span></div>
  </section>''',
  '''  <!-- 12/13 21:00 마감 기준 변경 7건 — 이전 내용 취소선 + 새 내용 병기 -->
  <section class="chgsec" aria-labelledby="chgtitle20261213">
    <div class="rh">
      <h2 id="chgtitle20261213">✏️ 12/13 변경 7건 · 21:00 마감</h2>
      <span class="rev">삭제선 표시</span>
    </div>
    <p class="csub">취소선 = 바뀌기 전 내용 · 파란 표시 = 지금 적용되는 내용. 17:55 판에서 바뀐 값은 지우지 않고 그대로 긋고 새 값을 옆에 남깁니다.</p>
    <div class="chgrow"><span class="lb">주나Market SNS</span><span class="ts"><del>하루 2회(10:30·19:30)</del><span class="arw">→</span><ins>하루 3회(12/14~)</ins></span></div>
    <div class="chgrow"><span class="lb">주나Market 시간</span><span class="ts"><del>10:30 · 15:00 · 19:30</del><span class="arw">→</span><ins>09:00 · 13:30 · 18:00</ins> <span class="tiny">(21:00 확정 · 12/14~)</span></span></div>
    <div class="chgrow"><span class="lb">프렌다 콘텐츠</span><span class="ts"><del>130종 제작 진행</del><span class="arw">→</span><del>정규 ★5 130종 완결 · 엑스트레저 3탄부터 역순(12/14~1/26)</del><span class="arw">→</span><ins>앞면·쇼츠·3컷 뒷면 130종 전원 + 4컷 스토어 안내 최종본</ins></span></div>
    <div class="chgrow"><span class="lb">무한다이노 3채널 <em class="newtag">NEW</em></span><span class="ts"><ins>3-3-001 인스타 4컷 캐러셀 · 스레드 4컷 · X 4컷 게시(20:43~20:49) · 유튜브 보류</ins></span></div>
    <div class="chgrow"><span class="lb">운영현황 1장 보고서 <em class="newtag">NEW</em></span><span class="ts"><ins>SNS·블로그 운영현황 PNG·PDF 1장 완성 · 5인 호칭("대표님"·비서 간 이름만) 전수 점검 완료</ins></span></div>
    <div class="chgrow"><span class="lb">주말 저녁 블로그</span><span class="ts"><del>주말 포함 매일 오전·저녁 2편</del><span class="arw">→</span><ins>주말(토·일) 저녁 휴무 · 오전 1편만(12/13~)</ins></span></div>
    <div class="chgrow"><span class="lb">블로그 복붙 창구</span><span class="ts"><del>홈비·위즈·골든 병행 전달</del><span class="arw">→</span><ins>골든 창구 일원화 · Part 1/2 형식(12/14~)</ins></span></div>
  </section>''')

# 7. CSS: NEW 태그
R('''  .chgrow .ts{flex:1 1 260px;min-width:0;color:var(--text-2)}''',
  '''  .chgrow .ts{flex:1 1 260px;min-width:0;color:var(--text-2)}
  .chgrow .newtag{font-style:normal;font-size:9.5px;font-weight:900;letter-spacing:.04em;color:#fff;background:var(--accent);border-radius:999px;padding:1px 6px;margin-left:4px;vertical-align:1px}''')

out = src
missing = []
for old, new in reps:
    c = out.count(old)
    if c != 1:
        missing.append((c, old[:80]))
        continue
    out = out.replace(old, new)

if missing:
    for c, s in missing:
        print("FAIL count=%d :: %s" % (c, s), file=sys.stderr)
    sys.exit(1)

io.open(PATH, "w", encoding="utf-8").write(out)
print("ok", len(reps), "replacements; bytes", len(out))
