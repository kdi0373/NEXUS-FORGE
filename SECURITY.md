# 보안 정책 (Security Policy)

## 2026-12-31 — 현재 상태 (Current status)

Worker 5대 NAT 링크 해제, 내부망 SSH 이관, 내부 DNS/NTP 및 프록시 시험 완료. SELinux Enforcing 유지. (Five NAT links down, internal management and shared services verified with SELinux enforcing.)

[2026-12-31 · 분산 처리 및 AI 자동 수정 (Distributed processing and AI repair)](docs/deployment-2026-12-31-ai-repair.md)

## 이전 구성 기록 (Historical configuration, 2026-12-30)


## 적용 설정 — 전체 7대 (Applied Configuration — Seven Nodes)
- SELinux 강제 모드 (Enforcing), firewalld 활성화 (Enabled).
- SSH TCP 22222, root 직접 로그인 및 비밀번호/키보드 대화형 인증 차단, 공개키 필수 (Root login, password and keyboard-interactive authentication disabled; public key required).
- 마스터는 Windows 관리 호스트만, 워커는 Windows와 마스터만 SSH 허용 (Master accepts SSH from Windows only; workers from Windows and Master only).
- SSH 포워딩/GSSAPI 관련 강화 설정 전체 7대 적용. 신규 Master X11 및 Remote 포워딩 실제 거부 확인. Local/direct TCP, Agent, StreamLocal 및 tunnel-device의 Master 개별 동작 시험 일부 미완료. (All seven hardened; controller fresh-session X11/remote rejection confirmed; additional individual runtime tests pending.)
- 마스터 Ansible 키 암호화 및 Agent 8시간 등록 (Encrypted Ansible key with eight-hour agent lifetime).

## 구축 및 시험 중 (Implemented Pilot)
- 전용 Security VM 및 Squid TCP3128, 기본 거부 ACL, TLS 복호화 없음. GitHub/미허가 호스트의 CONNECT 200/403 시험 성공(로컬 및 Worker01 경유). (Dedicated Security VM and default-deny proxy; local and remote permit/deny tested.)
- VMnet2 Host-only 및 Security/Worker01 내부망 구성; 제한된 프록시 리스너/접근 규칙, 서비스 자동 시작 설정. Master 내부 NIC 및 나머지 노드 이관 대기; 기존 NAT 유지. 전체 외부 통신 강제 차단 미완료. (Partial internal network migration; existing NAT retained, full enforcement pending.)

## 계획 (Planned Controls)
- 직접 인터넷 및 IPv6 우회 차단 검증, DNS/NTP 별도 통제, AI 실행 계정 최소 권한 (Verify direct internet and IPv6 bypass prevention, control DNS/NTP separately, least-privilege AI accounts).
- 승인 도메인도 데이터 유출 경로가 될 수 있음 (Approved domains can still enable data exfiltration). 호스트 관리자 권한 및 Windows 우회 경로 별도 관리 (Manage host privileges and Windows bypass paths separately).

## 저장소 정책 (Repository Policy)
개인키, 비밀번호, 토큰, 실제 인증정보, 운영 백업 및 로그는 비공개 저장소에도 커밋하지 않는다. (Never commit private keys, passwords, tokens, credentials, operational backups or logs, even to private repositories.) 기존 백업은 서버 내부 root 전용이며 실제 서비스 복구는 미시험 (Existing backups are root-only and live service recovery is untested).
