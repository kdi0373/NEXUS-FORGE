# 변경 이력 (Changelog)

## 2026-12-31 — AI 자동 수정 (AI repair)

[2026-12-31 · 분산 처리 및 AI 자동 수정 (Distributed processing and AI repair)](docs/deployment-2026-12-31-ai-repair.md)

개발 계획 14/16단계(87.5%) 시연 완료. Worker 5대 분산 처리와 Codex 자동 수정 후 원격 QA 6/6 통과. 다음 작업은 15-1 RAG 지식 저장소 및 문서 디렉터리 설계 (Design the knowledge store and document layout). (Five workers verified. One repair passed all six remote cases.)


## 2026-12-30 — 외부 통신 파일럿 (Egress Pilot)
- 기존 SSH 세션과 신규 연결의 정책 차이를 실증하고 Master X11/Remote 거부를 신규 인증 세션에서 검증했다. 16:41 접속은 신규 연결이 아니었음을 정정한다. 그 외 개별 런타임 시험은 미완료다. (Verified fresh-session X11/remote denial; corrected the earlier fresh-session classification.)
- Security에 Squid 6.10 설치, 기본 거부 ACL 및 HTTPS GitHub 허용/미허가 도메인 차단 로컬 시험 성공. (Installed and tested Squid with default-deny policy.)
- VMnet2 Host-only 개발망 생성(DHCP off), Security·Worker01의 별도 내부 NIC 및 고정 IP 프로필 적용. Master 내부 NIC는 미인식. 기존 NAT는 유지하였다. (Created internal network and configured two nodes; controller NIC pending, NAT retained.)
- Worker01 내부 주소에서 Security 프록시 CONNECT 200/403 확인; 제한적인 방화벽 규칙 및 Squid 자동 시작 설정. 전체 egress 강제 차단은 미완료. (Verified remote pilot and persistent settings; enforcement pending.)
- [상세 작업 및 재개 지점 (Pilot and resume point)](docs/deployment-2026-12-30-proxy-pilot.md)

## 2026-12-30 — 선행 보안 체크포인트 (Earlier Security Checkpoint)
- AC 자동 절전 차단이 재부팅 후 유지됨을 확인하고, Windows 기본/예비 NTP 서버를 변경하여 수동 및 최초 후속 자동 동기화 성공을 확인했다. 장기 안정성 및 측정 오차 목표는 관찰 중이다. (Verified persistent AC sleep mitigation, changed primary/fallback Windows NTP sources, and observed manual and first subsequent automatic sync; long-term stability and offset target remain under observation.)
- 7대 기동, Ansible 연결 및 Linux 시간 동기화 정상 확인; 기존 원격 노드 6대의 재부팅 후 SSH 보안 정책 유지 재검증. (Verified all seven running, Ansible connectivity and Linux time synchronization; rechecked effective SSH policies on six previously hardened remote nodes after reboot.)
- Master 후보 설정 및 자동 복구 사전 검사, timed rollback, SSH reload, 관리 접속 및 원격 sudo 검증 후 타이머 해제. 전체 7대의 설정 적용 확인. (Validated controller candidate and rollback preflight, armed timed rollback, reloaded SSH, verified management access and remote sudo, then disarmed; all seven configurations confirmed.)
- 당시 Master 실제 포워딩 차단 시험은 미검증으로 기록했다. 상단 신규 파일럿 기록에서 일부 실증을 추가했으며 SEC-06 최종 승인 및 외부 통신 강제 제어는 미완료다. (Runtime denial was unverified at this earlier checkpoint; later partial tests are recorded above. Final acceptance and full enforcement pending.)
- [상세 작업 기록 (Detailed checkpoint)](docs/deployment-2026-12-30-security-checkpoint.md)

## 2026-12-29
- Worker 5대와 Security 서버의 SSH 포워딩 강화 및 개별 시험 완료; Master 적용 보류. (Hardened and individually tested five workers and security node; controller deferred.)
- 호스트 절전과 시간 점프, 지연 롤백을 조사하고 Worker 복구 및 재적용 확인. AC 절전 설정 변경 및 Windows NTP 백업을 수행했다. (Investigated host sleep, clock jumps and delayed rollback; verified worker recovery/reapplication; changed AC sleep settings and backed up Windows NTP.)
- [상세 작업 기록 (Detailed checkpoint)](docs/deployment-2026-12-29-security-checkpoint.md)

## 2026-12-14
- SSH Agent 단일 systemd 사용자 서비스 및 재부팅 후 키 등록 검증 (Verified single systemd user agent and post-reboot key loading).
- 전체 6대 SSH 공개키 전용 인증 검증 완료 (Verified public-key-only SSH authentication on all six servers).
- 외부 통신 사전 조사, 설정 백업, 체크섬 검증 및 복원 데이터 시험 완료 (Completed outbound preflight, configuration backups, checksum and restore data tests).
- Worker05 프록시 계획을 전용 보안 VM 방식으로 변경 결정 (Selected dedicated Security VM instead of Worker05 proxy).
- GitHub 초기 프로젝트 문서 등록 (Initialized GitHub project documentation).
- 한글(영문) 문서 작성 표준 적용 (Applied Korean-first bilingual documentation standard).

## 이전 구축 (Previous Deployment)
- VMware/Rocky Linux 6대 구성, 고정 IP, Ansible 관리 환경 구축 (Configured six VMs, static IPs and Ansible management).
- 머신 ID 및 SSH 호스트 키 고유화, SSH 22222 및 접근 제한 적용 (Unique machine IDs and SSH host keys, port 22222 and access restrictions).
