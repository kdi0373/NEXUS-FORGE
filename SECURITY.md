# 보안 정책

## 적용 완료 (기존 6대)
- SELinux Enforcing, firewalld 활성화.
- SSH TCP 22222, root 직접 로그인 및 비밀번호/keyboard-interactive 인증 차단, 공개키 필수.
- Master는 Windows 관리 호스트만, Worker는 Windows와 Master만 SSH 허용.
- X11 및 agent forwarding 차단. TCP/streamlocal forwarding 추가 검토 필요.
- Master Ansible 키는 암호화 및 Agent 8시간 등록 방식.

## 계획
- 전용 Security VM 및 격리된 개발망, Squid TCP3128, 기본 거부 도메인 ACL, TLS 복호화 없음.
- 직접 인터넷 및 IPv6 우회 경로 차단 검증, DNS/NTP 별도 통제, AI 실행 계정 최소 권한.
- 승인 도메인도 데이터 유출 경로가 될 수 있음. 호스트 관리자 권한 및 Windows 우회 경로 별도 관리.

## 저장소 정책
개인키, 비밀번호, 토큰, 실제 인증정보, 운영 백업 및 로그는 커밋하지 않는다. 비공개 저장소라도 동일하게 적용한다. 기존 백업은 서버 내부 root 전용이며 실제 서비스 복구는 미시험.
