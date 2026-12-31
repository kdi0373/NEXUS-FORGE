# 구축 진행 현황 (Deployment Progress)

## 2026-12-31 — 현재 상태 (Current status)

[2026-12-31 · 분산 처리 및 AI 자동 수정 (Distributed processing and AI repair)](docs/deployment-2026-12-31-ai-repair.md)

개발 계획 14/16단계(87.5%) 시연 완료. Worker 5대 분산 처리와 Codex 자동 수정 후 원격 QA 6/6 통과. 다음 작업은 15-1 RAG 지식 저장소 및 문서 디렉터리 설계 (Design the knowledge store and document layout). (Five workers verified. One repair passed all six remote cases.)


## 이전 체크포인트 (Previous checkpoint) — 2026-12-30

| 항목 (Workstream) | 상태 (Status) |
|---|---|
| 7대 가동 및 원격 관리 (Seven nodes running/managed) | 확인 완료 (Verified) |
| SSH 포워딩 강화 설정 (SSH forwarding hardening configuration) | 7/7 적용 및 확정 (Applied and finalized) |
| Linux NTP (Linux time synchronization) | 7/7 동기화 확인 (Observed synchronized) |
| Windows NTP (Windows time synchronization) | 최초 후속 자동 동기화 확인; 장기 안정성 및 오차 목표 관찰 중 (First automatic update observed; monitoring stability and offset) |
| SEC-06 | 8/10 (80%); 09 최종 검증/10 최종 결과 등록 미완료 (Final verification and final record pending) |
| 현행 보안 로드맵 (Current security roadmap) | 5/14 (35.7%) |
| 실제 Master 포워딩 거부 시험 (Controller runtime forwarding denial) | 신규 연결 X11/Remote 거부 확인; Local/direct, Agent, StreamLocal, tunnel-device 개별 시험 미완료 (X11/remote verified; other individual tests pending) |
| 전용 Security Squid | 설치·로컬 ACL 및 자동 시작 설정 완료; 재부팅 지속성 미검증 (Installed, local ACL tested, enabled; reboot persistence untested) |
| 내부 개발망 (Internal VMnet2) | Host-only, DHCP off; Security·Worker01 내부 고정 IP 설정 완료; Master 신규 NIC 미인식 (Two nodes configured, controller pending) |
| Worker01 프록시 시험 (Worker01 proxy pilot) | CONNECT 허용 200/차단 403 확인 (Verified) |
| 외부 통신 강제 제어 및 우회 방지 (Enforced egress and bypass prevention) | 직접 NAT 유지; 이관, DNS/NTP/저장소, IPv4/IPv6 및 Windows 우회 검증 미완료 (Direct NAT retained, migration and bypass controls pending) |

**다음 재개 지점 (Resume point): Master의 실제 두 번째 NIC/내부 고정 IP → Worker01 내부 SSH 관리 경로 확보 → 통제된 NAT 차단 및 우회 검증. 완료된 Security/Worker01 내부 IP와 Squid 시험은 반복하지 않는다.**

자세한 검증 범위, 한계 및 재개 순서는 [2026-12-30 외부 통신 파일럿 (Egress Pilot)](docs/deployment-2026-12-30-proxy-pilot.md) 및 [선행 보안 체크포인트 (Earlier Security Checkpoint)](docs/deployment-2026-12-30-security-checkpoint.md)를 참조한다. 기존 단계 지표와 현행 지표는 서로 다른 범위이므로 합산하지 않는다. (See the latest checkpoint for evidence, caveats and next steps. Historical and current progress counters cover different scopes and must not be combined.)

## 이전 구축 기준 (Historical Deployment Baseline) — 2026-12-14


보안 단계 (Security Stages): 19/21 (90.5%). 단계 20 (Stage 20): 4/10 (40%). 단계 수 기준이며 실제 작업량 비율은 아님 (Stage-count metrics, not effort estimates).

| 단계 (Stage) | 상태 (Status) |
|---|---|
| 01~14 마스터 SSH, Ansible, 인증키, 사전 점검 (Master SSH, Ansible, Keys, Preflight) | 완료 (Complete) |
| 15 워커 머신 ID 고유화 (Unique Worker Machine IDs) | 완료 (Complete) |
| 16 전체 SSH 호스트 키 고유화 (Unique SSH Host Keys) | 완료 (Complete) |
| 17 워커 SSH 22222 (Worker SSH Port Migration) | 완료 (Complete) |
| 18 SSH 방화벽 접근 제한 (SSH Firewall Restrictions) | 완료 (Complete) |
| 19 공개키 전용 인증 (Public-key-only Authentication) | 완료 (Complete) |
| 20 외부 통신 보안 (Outbound Security) | 진행 중 (In Progress) |
| 21 최종 보안 검증 (Final Security Verification) | 대기 (Pending) |

## 단계 20 (Stage 20)

| 세부 단계 (Substage) | 상태 (Status) |
|---|---|
| 01 네트워크 조사 (Network Survey) | 완료 (Complete) |
| 02 패키지 조사 (Package Survey) | 완료 (Complete) |
| 03 설치 사전 조사 (Installation Preflight) | 완료 (Complete) |
| 04 백업 및 복구 데이터 검증 (Backup and Restore Data Verification) | 완료 (Complete) |
| 05 전용 보안 VM 구축 (Dedicated Security VM Deployment) | 이후 기동 및 Squid 구축 확인 (Deployed; verified 2026-12-30) |
| 06 접근 제어 목록 (ACL) | GitHub 허용/기타 도메인 차단 파일럿 확인; 운영 허용 목록 추가 필요 (Pilot verified; operational allowlist pending) |
| 07 DNS/NTP/저장소 (DNS/NTP/Repositories) | 예정 (Planned) |
| 08 SSH 터널 및 외부 통신 시험 정책 (SSH Tunnel and Egress Trial Policy) | SSH 강화 및 시험용 프록시 적용; 최종 검증 보류 (Partially verified) |
| 09 워커01 시험 (Worker01 Pilot) | 프록시 허용/차단 성공; 직접 NAT 차단 전 (Proxy verified; direct NAT retained) |
| 10 순차 이관 및 검증 (Phased Migration and Verification) | 예정 (Planned) |

백업 6/6 SHA256 및 gzip 정상, 설정 비교 일치, 임시 디렉터리 복원 성공 (All six backups passed checksum, compression, configuration comparison and temporary extraction checks). 실제 운영 복구와 SELinux 메타데이터 복원은 미시험 (Live recovery and SELinux metadata restoration remain untested).
