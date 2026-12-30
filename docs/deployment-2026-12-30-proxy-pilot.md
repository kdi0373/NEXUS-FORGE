# 외부 통신 제어 파일럿 체크포인트 (Egress Control Pilot Checkpoint) — 2026-12-30, 17:56 KST

> 운영자가 제공한 실행 결과 기준. SSH 설정 7/7 적용, 중앙 서버 X11/Remote 포워딩 실증, Security–Worker01 프록시 통신 시험 성공. 전체 외부 통신 강제 제어 및 최종 보안 승인은 미완료다.
>
> Operator-reported results: SSH configuration applied on seven nodes; controller X11/remote forwarding tests and Security–Worker01 proxy pilot succeeded. Full egress enforcement and final security acceptance remain pending.

[당일 선행 체크포인트 (Earlier checkpoint)](deployment-2026-12-30-security-checkpoint.md)

## 1. SSH 런타임 검증과 교정 (SSH Runtime Verification and Correction)

- 16:39 KST 중앙 관리 서버의 강화 설정 적용 및 reload 이후에도, 16:16 KST에 생성된 기존 SSH 세션은 예전 정책으로 원격 포워딩 수신 소켓을 열 수 있었다. 16:41의 관리 시험을 신규 SSH 연결로 분류했던 판단은 정정한다. (A session started at 16:16 retained its old policy after the 16:39 reload; the 16:41 session was not a fresh connection.)
- 17:16 KST 독립 신규 SSH 연결로 공개키 인증 성공 및 X11 요청 거부 메시지를 확인했다. (Fresh authenticated connection and explicit X11 rejection observed.)
- 초기 Remote 실패는 수신 포트 중복과 구분되지 않았다. 기존 세션 종료 및 수신 소켓 해제 후 다른 시험용 포트로 요청하였다. 신규 포워딩 규칙 실패 표시와 실제 수신 포트 미생성을 함께 확인했다. (After closing the old session and freeing its listener, a distinct remote-forward request in the fresh session failed and created no listener.)
- 중앙 서버 Local/direct TCP, Agent, StreamLocal 및 tunnel-device의 개별 런타임 거부 시험은 별도로 완료하지 않았다. 설정 검증과 동작 실증을 구분한다. 남은 임시 실패 규칙은 제거하도록 안내했으나 화면에서 제거 완료 또는 영구 저장 여부는 확인되지 않았다. (Individual runtime denial tests for those other modes and client-side cleanup remain unconfirmed.)
- SSH 서비스 재시작이나 인증 완화 없이 완료했다. SEC-06 최종 승인과 단계 수는 부분 검증을 완료로 계산하지 않는다. (No SSH restart or authentication weakening; partial verification does not close remaining gates.)

## 2. Security 프록시 설치 및 로컬 검증 (Installation and Local Pilot)

| 작업 (Work) | 결과 (Result) |
|---|---|
| Squid 설치 (Installation) | 6.10-15.el10_3.1, Rocky AppStream; 68 packages including dependencies; DNF success |
| 기존 설정 백업 (Configuration backup) | Root-only local backup created; real restore not tested |
| ACL 설정 및 검사 (ACL and syntax validation) | Syntax parse passed |
| 리스너 (Listener) | TCP 3128; initially loopback only |
| 허용 시험 (Allowed CONNECT) | github.com:443 — 200; TLS request succeeded |
| 차단 시험 (Denied CONNECT) | example.com:443 — 403 |
| 접근 기록 (Access logs) | TCP_TUNNEL/200 and TCP_DENIED/403 observed |

파일럿 정책은 명시적으로 허용한 GitHub 호스트 및 HTTPS CONNECT 443만 사용하도록 구성하고 나머지를 기본 거부했다. 숫자 IP 직접 요청과 선택된 사설/로컬 목적지 범위 차단 규칙을 설정했으나 이들 각각의 실증 시험은 아직 하지 않았다. TLS 복호화 및 콘텐츠 검사 없음; 허용 도메인을 통한 데이터 유출은 별도 위험이다. (Exact-host allowlist and CONNECT 443 only, default deny. IP-literal and selected local/private destination controls configured, not individually tested. No TLS interception or content inspection.)

## 3. 내부 개발망 형성 (Internal Development Network)

| 항목 (Item) | 확인 결과 (Observed result) |
|---|---|
| VMware VMnet2 | 신규 Host-only 네트워크 생성, DHCP 꺼짐, Windows 호스트 가상 어댑터 연결 (Created, DHCP disabled, host adapter connected) |
| Security | 기존 NAT 어댑터 유지/복구, 별도 내부 어댑터 및 고정 IPv4 프로필 활성화 (Dual NIC and static internal profile active) |
| Worker01-FE | 기존 NAT 유지, 별도 내부 어댑터 및 고정 IPv4 프로필 활성화 (Dual NIC and static internal profile active) |
| Master | 새 카드 미인식; 내부 IP 작업은 변경 전 중단 (New NIC not detected; no internal-IP change applied) |
| 내부망 프로필 (Internal profiles) | Security and Worker01: autoconnect configured, no new default route, IPv6 disabled on new profile, drop zone |
| 기존 외부망 (Existing NAT) | Security 및 Worker01 기본 경로 유지 확인; 기존 어댑터 오설정에 따른 Security SSH 장애는 NAT 복구 후 해결 (Default routes unchanged; Security SSH recovered after restoring original NAT adapter) |

실제 전체 개발망 이관 전 단계이며, Windows 호스트 가상 어댑터는 관리 목적이다. Windows ICS, 호스트 라우팅, 다른 VM 및 IPv6 우회 경로는 검증되지 않았다. (Partial migration; host adapter for management. Host ICS/routing, other VM paths and IPv6 bypass not validated.)

## 4. Worker01–Security 프록시 시험 (Remote Pilot) — 17:56 KST

- Security Squid의 내부망 리스너 추가, 기존 로컬 리스너 유지, Worker01 내부 출발지 허용 ACL 및 제한된 firewalld rich rule 적용. 해당 규칙의 runtime/permanent 적용 성공; 방화벽 전체 reload 미수행. (Added internal listener and Worker01-specific ACL/firewall rule; both runtime and permanent rule updates succeeded without global firewall reload.)
- Squid 재시작 예약이 아닌 서비스 자동 시작 설정(enabled)을 적용했다. 실제 재부팅 후 유지 여부는 아직 별도 검증하지 않았다. (Enabled at boot; reboot persistence not empirically established.)
- Worker01 내부 인터페이스 주소를 지정하고 명시적 프록시 경유 HTTPS 요청 시험: github.com **CONNECT 200**, example.com **CONNECT 403**. Ansible rc=0. (Explicit proxy requests bound to Worker01's internal address produced the expected CONNECT results.)
- 위 상태 코드는 프록시 CONNECT 결과이며 모든 HTTPS 응답/서비스의 접근 가능성 또는 우회 차단 보증이 아니다. (CONNECT status, not a guarantee of arbitrary application access or comprehensive enforcement.)

## 5. 현재 경계와 다음 재개 지점 (Boundary and Resume Point)

**완료된 설정을 재적용하지 않는다. (Do not reapply completed work.)**

1. Master VM의 기존 NAT 카드를 유지하고 실제 두 번째 VMnet2 카드를 연결한 뒤 내부 고정 IP만 적용한다. Worker01/Security의 완료된 내부망 구성은 건드리지 않는다. (Complete only controller internal NIC/IP.)
2. Worker01의 새 내부망 관리 경로에 필요한 SSH 소스 제한/방화벽/키 옵션을 검토하고 최소 범위로 허용한다. 기존 호스트 키 검증을 유지한 독립 신규 SSH 연결을 확보한다. (Establish a fresh authenticated management path on the internal network.)
3. Worker01에서 필요한 DNS/NTP/저장소 의존성 및 Windows 호스트를 통한 우회 경로를 고려한 뒤, VMware 콘솔 복구 경로를 확보하여 기존 NAT 연결을 통제된 방식으로 차단한다. (Controlled NAT disconnection with recovery access after dependency and bypass considerations.)
4. 허용 프록시 요청과 직접 IPv4/IPv6 우회 차단을 검증하고 순차 확대한다. 이후 Python/Git, Redis/Celery, LangGraph, Codex, RAG, 멀티 에이전트 개발로 진행한다. (Verify allowed proxy and direct IPv4/IPv6 bypass denial, expand in phases, then proceed to AI tooling.)

중요: Worker01 및 Master의 직접 NAT 인터넷 경로는 현재 유지되어 있다. 따라서 전체 강제 egress 보안 구축은 미완료다. 다른 Worker 서버는 아직 신규 내부망 이관 대상이다. (Direct NAT remains; full egress enforcement is incomplete. Other workers await migration.)

## 6. 작업 운영 및 공개 범위 (Workflow and Publication)

- 완료한 작업은 장애/필요한 변경이 없는 한 반복하지 않는다. 명령어는 매번 자체 완결형으로 제공하며 대상 서버 및 적용 범위를 명시한다. 신규 작업은 가능한 한 Master/Ansible로 묶어 실행하고 필요한 변경 전 백업/검증을 함께 수행한다. (Avoid repetitive checks, supply complete copy-ready commands and targets, use targeted Ansible and backup/validation as needed.)
- 본 문서는 공개용 작업 요약이다. 실제 운영 스크립트/설정 파일 동기화가 아니며 내부 주소, 인증정보, 키 지문, 원본 운영 로그, 로컬 백업 경로와 세부 접근 정책 파일은 새로 공개하지 않는다. (Public-safe summary; no live server source synchronization or newly published private addressing, credentials, fingerprints, raw logs, backup paths or detailed ACL files.)
