#!/usr/bin/env python3
import io, sys
PATH = "index.html"
out = io.open(PATH, encoding="utf-8").read()
reps = []
def R(o, n): reps.append((o, n))

# A. SNS 운영 rnote — 12/14 시간 변경
R('12/14부터 하루 3회(10:30 카드뉴스 6장·스레드·X / 15:00 세 번째 타임 / 19:30 유튜브 쇼츠 35초·인스타 릴스)',
  '12/14부터 하루 3회(<del>10:30 카드뉴스 6장·스레드·X / 15:00 세 번째 타임 / 19:30 유튜브 쇼츠 35초·인스타 릴스</del> <ins>09:00 카드뉴스 6장·스레드·X / 13:30 세 번째 타임 / 18:00 유튜브 쇼츠 35초·인스타 릴스</ins>)')

# B. 주나마켓 카드 리스트
R('''          <li><b>오전 10:30</b> 카드뉴스 6장 · 스레드 · X</li>
          <li><b>낮 15:00</b> 세 번째 타임 <span class="tiny">(12/14 신설)</span></li>
          <li><b>저녁 19:30</b> 유튜브 쇼츠 35초 · 인스타 릴스 · 확산</li>
          <li><del>130종 제작 진행</del> <ins>정규 ★5 13개 탄 130종 완결</ins> — <b>엑스트레저 3탄부터 역순</b>으로 <b>12/14~1/26(44일치)</b> 업로드</li>''',
  '''          <li><b>오전 <del>10:30</del> <ins>09:00</ins></b> 카드뉴스 6장 · 스레드 · X</li>
          <li><b>낮 <del>15:00</del> <ins>13:30</ins></b> 세 번째 타임 <span class="tiny">(12/14 신설)</span></li>
          <li><b>저녁 <del>19:30</del> <ins>18:00</ins></b> 유튜브 쇼츠 35초 · 인스타 릴스 · 확산</li>
          <li><del>130종 제작 진행</del> <del>정규 ★5 13개 탄 130종 완결</del> <ins>앞면·쇼츠·3컷 뒷면 130종 전원 + 4컷 스토어 안내 최종본</ins> — <b>엑스트레저 3탄부터 역순</b>으로 <b>12/14~1/26(44일치)</b> 업로드</li>''')

# C. sflow 130종
R('<span class="st"><del>130종 제작 진행</del> <ins>정규 ★5 130종 완결</ins></span>',
  '<span class="st"><del>130종 제작 진행</del> <ins>앞면·쇼츠·3컷 뒷면 130종 전원 + 4컷 스토어 안내</ins></span>')

# D. 업무용 SNS rnote 안의 주나마켓 시간
R('12/14부터 하루 3회(10:30·15:00·19:30)',
  '12/14부터 하루 3회(<del>10:30·15:00·19:30</del> <ins>09:00·13:30·18:00</ins>)')

# E. 셀러 카드
R('<li><span class="b">•</span><span><strong>주나마켓용 SNS 준비</strong> — 오늘 10:30 카드뉴스 6장 · 19:30 쇼츠 35초, <strong>내일(12/14)부터 15:00 추가해 하루 3회</strong> · 프렌다 130종 역순, 인스타 계정 승인 필요</span></li>',
  '<li><span class="b">•</span><span><strong>주나마켓용 SNS 시간 변경</strong> — 내일(12/14)부터 하루 3회 <del>10:30 · 15:00 · 19:30</del> <ins>09:00 · 13:30 · 18:00</ins> · 프렌다 130종 역순, 인스타 계정 승인 필요</span></li>')

# F. 결정 대기 헤더·안내
R('''      <span class="count">6건</span>
      <span class="hint">체크는 이 브라우저에만 · 결재·발행·외부 발신은 대표님 승인 전 진행하지 않습니다</span>''',
  '''      <span class="count">10건</span>
      <span class="hint">21:00 마감 기준 · 상위 6건 표시(나머지는 레포트 6쪽) · 체크는 이 브라우저에만</span>''')

R('<span class="tiny">07:00 아침 브리핑 기준 · 다음 갱신 12/13 21:00 일일 마감</span>',
  '<span class="tiny">21:00 일일 마감 기준 · 다음 갱신 12/14 07:00 아침 브리핑</span>')

# G. 증시 헤더
R('''      <h2 id="market">증시 · 환율 핵심 · 12/13 07:00</h2>
      <span class="hint">미국·유럽 12/11(금) 마감 · 국내·아시아 12/11 종가 · 주말 휴장 · 환율 12/11 서울 종가 · 06:25 오전 트랙 반영</span>''',
  '''      <h2 id="market">증시 · 환율 핵심 · 12/13 21:00</h2>
      <span class="hint">주말 휴장 — 미국·유럽·국내·아시아 모두 12/11(금) 종가 · 환율 12/11 서울 종가 · 다음 갱신 12/14(월) 07:00</span>''')

# H. 푸터
R('<span>기준 2026-12-13 07:00 KST (아침 브리핑) · 갱신 07:00 / 21:00</span>',
  '<span>기준 2026-12-13 21:00 KST (일일 마감) · 갱신 07:00 / 21:00</span>')

# I. stale 배너
R('el.textContent = "2026-12-13 07:00 아침 브리핑 기준 · 5인 정상 · 보고 5건 수령 · SNS 10개 연결 · 결정 대기 6건 · 다음 갱신 12/13 21:00";',
  'el.textContent = "2026-12-13 21:00 일일 마감 기준 · 5인 정상 · 완료 41건 · 프렌다 130종 완결 · SNS 10개 연결 · 결정 대기 10건 · 다음 갱신 12/14 07:00";')

# J. 모달 푸터/서브
R('<span>2026-12-13 07:00 아침 브리핑 기준 · 실명·연락처 등 민감정보 제외</span>',
  '<span>2026-12-13 21:00 일일 마감 기준 · 실명·연락처 등 민감정보 제외</span>')
R("+ '<span>2026-12-13 07:00 아침 브리핑 · 5인 보고·검수 반영</span>';",
  "+ '<span>2026-12-13 21:00 일일 마감 · 5인 마감 보고 반영</span>';")

# K. 비서별 헤더 힌트
R('<span class="hint">12/13 07:00 아침 브리핑 · 카드를 눌러도 타임라인</span>',
  '<span class="hint">12/13 21:00 일일 마감 · 카드를 눌러도 타임라인</span>')

# L. 무한다이노 3채널 테스트 섹션 삽입
test_sec = '''  <!-- 🧪 무한다이노 3채널 테스트 (12/13 20:43~20:49 게시 완료) -->
  <section class="reorg" aria-labelledby="testtitle">
    <div class="rh">
      <h2 id="testtitle">🧪 무한다이노 3채널 테스트 · 12/13 완료</h2>
      <span class="stamp">20:43~20:49 게시</span>
      <span class="hint2">3-3-001 1종으로 인스타·스레드·X 형식 검증 · 유튜브는 보류 유지</span>
    </div>
    <div class="rgrid sns3">
      <div class="rc g4">
        <div class="n">인스타그램 <span>4컷 캐러셀</span></div>
        <div class="r">4:5 피드 영상 · 20:43</div>
        <ul>
          <li>1컷 <del>세로 쇼츠 그대로</del> <ins>4:5 피드 영상(1080×1350 · 18초)</ins></li>
          <li>2컷 앞면(<b>포켓몬 에너지</b> 수정본) → 3컷 뒷면 → 4컷 스토어 안내</li>
          <li>형식이 겹치던 선게시 릴스는 정리</li>
        </ul>
      </div>
      <div class="rc g4">
        <div class="n">스레드 <span>4컷 묶음</span></div>
        <div class="r">20:45</div>
        <ul>
          <li>쇼츠 → 앞면 → 뒷면 → 스토어 안내 4컷</li>
          <li>첫 댓글에 개별 상품 URL</li>
        </ul>
      </div>
      <div class="rc g4">
        <div class="n">X <span>4컷 묶음</span></div>
        <div class="r">20:49</div>
        <ul>
          <li>본문 링크 없이 4컷(140자 기준)</li>
          <li>첫 답글에 개별 상품 URL</li>
          <li>계정 graduated access로 검색 노출 제한 안내</li>
        </ul>
      </div>
    </div>
    <div class="sflow" role="note" aria-label="4컷 세트 순서">
      <span class="lb2">4컷 세트</span>
      <span class="st"><b>1컷</b> 쇼츠 18초</span>
      <span class="ar2">→</span>
      <span class="st"><b>2컷</b> 앞면 카드</span>
      <span class="ar2">→</span>
      <span class="st"><b>3컷</b> 뒷면(포켓몬 에너지)</span>
      <span class="ar2">→</span>
      <span class="st"><b>4컷</b> 스토어 안내 · QR</span>
    </div>
    <p class="rnote">무한다이노(<b>3-3-001</b>) 1종으로 먼저 형식을 검증했습니다. 앞면은 '포켓몬 에너지' 표기로 고친 수정본을 쓰고, 영상은 1080×1350 <b>4:5</b>(18초 · 오디오 원본)로 변환해 카드와 비율을 맞췄습니다. 인스타는 4컷 캐러셀, 스레드·X는 4컷 묶음에 첫 댓글(답글)로 상품 URL을 붙이는 방식으로 3채널 모두 게시를 마쳤고 <b>유튜브는 보류</b>입니다. 12/14 1일차부터 이 형식으로 이어갑니다.</p>
  </section>

'''
R('  <!-- 🔗 업무용 SNS × 시황 블로그 완전 연계 (2026-12-12 20:14 확정) -->',
  test_sec + '  <!-- 🔗 업무용 SNS × 시황 블로그 완전 연계 (2026-12-12 20:14 확정) -->')

# M. 비서별 카드 항목 추가
R('          <li><span class="b">•</span><span><strong>07:00 통합 아침 브리핑 전달</strong>',
  '''          <li><span class="b">•</span><span><strong>20:38~20:51 무한다이노 3채널 테스트</strong> — 앞면 '포켓몬 에너지' 수정 · 4:5 피드 영상(1080×1350·18초) 변환 → 인스타 4컷 캐러셀·스레드·X 게시 확인(유튜브 보류)</span></li>
          <li><span class="b">•</span><span><strong>19:31 SNS·블로그 운영현황 1장 보고서</strong> — 누가·무엇을·몇 시에 PNG·PDF 완성 · 17:31 5인 호칭<strong>('대표님'·비서 간 이름만)</strong> 전수 점검 완료</span></li>
          <li><span class="b">•</span><span><strong>07:00 통합 아침 브리핑 전달</strong>''')

R('          <li><span class="b">•</span><span><strong>06:00 자택·생활 아침 보고</strong>',
  '''          <li><span class="b">•</span><span><strong>20:47 프렌다 3컷 뒷면 130종 전원 반영</strong> — 위즈 30 · 서치 30 · 셀러 37 · 골든 30 업로드 검수까지 완료 · 4컷 스토어 안내 최종본 확정</span></li>
          <li><span class="b">•</span><span><strong>20:45 일일 마무리 레포트 9쪽 PDF · 이미지 10장</strong> — 드라이브 「2026-12-13」 업로드, 노션 3곳 · 슬랙 반영</span></li>
          <li><span class="b">•</span><span><strong>06:00 자택·생활 아침 보고</strong>''')

R('          <li><span class="b">•</span><span><strong>05:25 아침 보고</strong>',
  '''          <li><span class="b">•</span><span><strong>20:47 담당 3컷 뒷면 30종 업로드·검증</strong> — 무인 3탄 · 베스트태그 3탄 · 엑스트레저 2탄, 130종 뒷면 전량 반영 마감</span></li>
          <li><span class="b">•</span><span><strong>05:25 아침 보고</strong>''')

R('          <li><span class="b">•</span><span><strong>05:17~05:22 잡코리아 일일 점검</strong>',
  '''          <li><span class="b">•</span><span><strong>20:43~20:49 무한다이노 3채널 테스트 게시</strong> — 인스타 4컷 캐러셀 · 스레드 · X 4컷(첫 댓글 상품 URL) · 유튜브 보류</span></li>
          <li><span class="b">•</span><span><strong>19:47 엑스트레저 3탄 전수 완결 포함 41개 업로드</strong> — 3개 탄 33개를 더해 3컷 뒷면 담당분 마감</span></li>
          <li><span class="b">•</span><span><strong>05:17~05:22 잡코리아 일일 점검</strong>''')

R('          <li><span class="b">•</span><span><strong>06:25 오전 트랙 [미국·유럽] 주말 결산</strong>',
  '''          <li><span class="b">•</span><span><strong>19:34 3컷 뒷면 34개 업로드</strong> — 1일차 3종 + 4컷 공통 이미지 포함 · 19:19 엑스트레저 3탄 상품 URL 10건 추출해 12/14 원고 반영</span></li>
          <li><span class="b">•</span><span><strong>06:25 오전 트랙 [미국·유럽] 주말 결산</strong>''')

# 카드 foot 일부 갱신
R('<div class="foot"><span>동료 FC 회신 대기 · 오늘 결제 없음 · 1월 항공권 선택 대기</span><span class="more">타임라인 보기 ↗</span></div>',
  '<div class="foot"><span>21:00 일일 마감 전달 · 다음 갱신 12/14 07:00</span><span class="more">타임라인 보기 ↗</span></div>')
R('<div class="foot"><span>기획전 오늘 23:59 · 12:00·19:30 게시 승인 대기</span><span class="more">타임라인 보기 ↗</span></div>',
  '<div class="foot"><span>기획전 오늘 23:59 · 캐롯손보 22:30 재확인</span><span class="more">타임라인 보기 ↗</span></div>')
R('<div class="foot"><span>사람인·알바몬 보류 · 인스타 승인 대기</span><span class="more">타임라인 보기 ↗</span></div>',
  '<div class="foot"><span>3채널 테스트 완료 · 12/14 09:00 1일차 · 인스타 프로필 링크 대기</span><span class="more">타임라인 보기 ↗</span></div>')

# N. AGENTS 데이터 — 말풍선
R('bubbles:["브리핑 7쪽","보안 14건","기획전 23:59","항공권 대기"]',
  'bubbles:["130종 완결","3채널 테스트","1장 보고서","마감 41건"]')
R('bubbles:["2℃ 흐림","조회카드 140장","OAuth 전달","검수 통과"]',
  'bubbles:["130종 뒷면","레포트 9쪽","조회카드 140","드라이브 정리"]')
R('bubbles:["판매중 14","기획전 23:59","승인 2건","D-3"]',
  'bubbles:["30종 완료","기획전 23:59","캐롯 22:30","D-3"]')
R('bubbles:["변동 0건","A그룹 3명","결재 8일째","12/14 3타임"]',
  'bubbles:["3채널 게시","12/14 09:00","A그룹 3명","결재 8일째"]')
R('bubbles:["SOX +4.24%","다우 -0.31%","BTC 47,819","ECB·BOJ"]',
  'bubbles:["30종 업로드","SOX +4.24%","유튜브 기획","ECB·BOJ"]')

# N-2. AGENTS 타임라인 항목
R('        {t:"07:00", x:"통합 아침 브리핑 전달',
  '''        {t:"20:51", x:"무한다이노 3채널 테스트 확인 — 인스타 4컷 캐러셀 · 스레드 · X 4컷 게시(20:43~20:49), 유튜브 보류", s:"done"},
        {t:"20:38", x:"무한다이노 앞면 '포켓몬 에너지' 수정 · 4:5 피드 영상 변환(1080×1350·18초, 오디오 원본)", s:"done"},
        {t:"19:31", x:"SNS·블로그 운영현황 1장 보고서(PNG·PDF) 완성 · 17:31 5인 호칭('대표님'·비서 간 이름만) 전수 점검", s:"done"},
        {t:"07:00", x:"통합 아침 브리핑 전달''')

R('        {t:"06:00", x:"자택·생활 아침 보고',
  '''        {t:"20:45", x:"일일 마무리 레포트 9쪽 PDF · 4인 요약·웹툰 8장 취합 → 드라이브 「2026-12-13」 · 노션 3곳 · 슬랙", s:"done"},
        {t:"20:47", x:"프렌다 3컷 뒷면 130종 전원 반영 — 위즈 30·서치 30·셀러 37·골든 30 업로드 검수 완료, 4컷 스토어 안내 최종본", s:"done"},
        {t:"06:00", x:"자택·생활 아침 보고''')

R('        {t:"05:25", x:"아침 보고',
  '''        {t:"20:47", x:"담당 3컷 뒷면 30종 업로드·검증 — 무인 3탄·베스트태그 3탄·엑스트레저 2탄, 130종 뒷면 전량 반영 마감", s:"done"},
        {t:"05:25", x:"아침 보고''')

R('        {t:"05:22", x:"잡코리아 일일 점검',
  '''        {t:"20:43~20:49", x:"무한다이노 3채널 테스트 게시 — 인스타 4컷 캐러셀 · 스레드 · X 4컷(첫 댓글 상품 URL), 유튜브 보류", s:"done"},
        {t:"19:47", x:"엑스트레저 3탄 전수 완결 포함 41개 업로드 — 3개 탄 33개 추가", s:"done"},
        {t:"05:22", x:"잡코리아 일일 점검''')

R('        {t:"06:25", x:"오전 트랙 [미국·유럽] 주말 결산',
  '''        {t:"19:34", x:"3컷 뒷면 34개 업로드 — 1일차 3종 + 4컷 공통 이미지 · 19:19 엑스트레저 3탄 상품 URL 10건 추출", s:"done"},
        {t:"06:25", x:"오전 트랙 [미국·유럽] 주말 결산''')

# N-3. 셀러 타임라인 시간 변경
R('        {t:"10:30", x:"주나마켓용 SNS 1타임 — 카드뉴스 6장 · 스레드 · X 준비", s:"soon"},',
  '        {t:"09:00", x:"주나마켓용 SNS 1타임 <del>10:30</del> — 카드뉴스 6장 · 스레드 · X (12/14~)", s:"soon"},')
R('        {t:"19:30", x:"주나마켓용 SNS 2타임 — 쇼츠 35초 · 인스타 릴스 준비", s:"soon"},',
  '        {t:"18:00", x:"주나마켓용 SNS 3타임 <del>19:30</del> — 쇼츠 35초 · 인스타 릴스 (12/14~)", s:"soon"},')
R('        {t:"12/14", x:"주나마켓용 SNS 하루 3회로 확대 — 10:30 · 15:00 · 19:30, 프렌다 정규 ★5 130종 엑스트레저 3탄부터 역순(12/14~1/26 44일치)", s:"check"},',
  '        {t:"12/14", x:"주나마켓용 SNS 하루 3회 — <del>10:30 · 15:00 · 19:30</del> <ins>09:00 · 13:30 · 18:00</ins>, 프렌다 정규 ★5 130종 엑스트레저 3탄부터 역순(12/14~1/26 44일치)", s:"check"},')

missing = []
for o, n in reps:
    c = out.count(o)
    if c != 1:
        missing.append((c, o[:90]))
        continue
    out = out.replace(o, n, 1)
if missing:
    for c, s in missing:
        print("FAIL count=%d :: %s" % (c, s), file=sys.stderr)
    sys.exit(1)
io.open(PATH, "w", encoding="utf-8").write(out)
print("ok", len(reps), "replacements; bytes", len(out))
