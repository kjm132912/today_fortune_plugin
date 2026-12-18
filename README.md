# fortune-plugin

"오늘의 운세"라고 말하면 별자리·띠·MBTI·행운 요소 운세를 만들어 터미널에 보여 주고, 카카오톡 나와의 채팅으로 보냅니다. 내용은 Claude가 생성하는 오락용입니다.

## 구성
- Skill `daily-fortune`: 전체 흐름과 메시지 양식
- Hook `validate_fortune.py`: 카톡 전송 직전에 200자·양식·금지어 검사

## 필요한 것
- claude.ai에 연결된 PlayMCP 「카카오톡 나챗방」 (이 플러그인에는 포함되지 않음)
- Python 3
- `profile.json` (생일, MBTI). `profile.example.json`을 복사해 채웁니다. 개인 정보라 `.gitignore`로 저장소에서 제외했습니다.
- 현재 `SKILL.md`는 `C:\Users\Woori\14_claude\fortune-plugin\profile.json` 절대경로를 읽습니다. 다른 PC에서 쓰려면 이 경로를 본인 경로로 바꿔야 합니다.

## 설치
```
/plugin marketplace add kjm132912/today_fortune_plugin
/plugin install fortune-plugin@fortune-plugin
```
로컬에서는 `/plugin marketplace add C:\Users\Woori\14_claude\fortune-plugin`

## 사용
`오늘의 운세`

## 매일 아침 자동 실행
세션 내 Cron으로 예약합니다. Claude Code 세션이 켜져 있을 때만 실행됩니다.
