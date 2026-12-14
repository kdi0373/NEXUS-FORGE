# 보안 정책 (Security Policy)

## 적용 완료 — 기존 6대 (Implemented — Existing Six Servers)
- SELinux 강제 모드 (Enforcing), firewalld 활성화 (Enabled).
- SSH TCP 22222, root 직접 로그인 및 비밀번호/키보드 대화형 인증 차단, 공개키 필수 (Root login, password and keyboard-interactive authentication disabled; public key required).
- 마스터는 Windows 관리 호스트만, 워커는 Windows와 마스터만 SSH 허용 (Master accepts SSH from Windows only; workers from Windows and Master only).
- X11 및 에이전트 포워딩 차단 (X11 and Agent Forwarding Disabled). TCP/streamlocal 포워딩 추가 검토 필요 (Further review required).
- 마스터 Ansible 키 암호화 및 Agent 8시간 등록 (Encrypted Ansible key with eight-hour agent lifetime).

## 계획 (Planned Controls)
- 전용 보안 VM, 격리 개발망, Squid TCP3128, 기본 거부 도메인 ACL, TLS 복호화 없음 (Dedicated Security VM, isolated development network, default-deny domain ACL, no TLS interception).
- 직접 인터넷 및 IPv6 우회 차단 검증, DNS/NTP 별도 통제, AI 실행 계정 최소 권한 (Verify direct internet and IPv6 bypass prevention, control DNS/NTP separately, least-privilege AI accounts).
- 승인 도메인도 데이터 유출 경로가 될 수 있음 (Approved domains can still enable data exfiltration). 호스트 관리자 권한 및 Windows 우회 경로 별도 관리 (Manage host privileges and Windows bypass paths separately).

## 저장소 정책 (Repository Policy)
개인키, 비밀번호, 토큰, 실제 인증정보, 운영 백업 및 로그는 비공개 저장소에도 커밋하지 않는다. (Never commit private keys, passwords, tokens, credentials, operational backups or logs, even to private repositories.) 기존 백업은 서버 내부 root 전용이며 실제 서비스 복구는 미시험 (Existing backups are root-only and live service recovery is untested).
