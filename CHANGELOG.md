# 변경 이력 (Changelog)

## 2026-12-30 — 보안 체크포인트 (Security Checkpoint)
- AC 자동 절전 차단이 재부팅 후 유지됨을 확인하고, Windows 기본/예비 NTP 서버를 변경하여 수동 및 최초 후속 자동 동기화 성공을 확인했다. 장기 안정성 및 측정 오차 목표는 관찰 중이다. (Verified persistent AC sleep mitigation, changed primary/fallback Windows NTP sources, and observed manual and first subsequent automatic sync; long-term stability and offset target remain under observation.)
- 7대 기동, Ansible 연결 및 Linux 시간 동기화 정상 확인; 기존 원격 노드 6대의 재부팅 후 SSH 보안 정책 유지 재검증. (Verified all seven running, Ansible connectivity and Linux time synchronization; rechecked effective SSH policies on six previously hardened remote nodes after reboot.)
- Master 후보 설정 및 자동 복구 사전 검사, timed rollback, SSH reload, 신규 관리 접속 및 원격 sudo 검증 후 타이머 해제. 전체 7대의 설정 적용 확인. (Validated controller candidate and rollback preflight, armed timed rollback, reloaded SSH, verified fresh access and remote sudo, then disarmed; all seven configurations confirmed.)
- Master 실제 포워딩 차단 시험은 미검증으로 기록; SEC-06 8/10, 최종 승인 및 외부 통신 통제 미완료. (Controller runtime forwarding denial remains unverified; SEC-06 8/10, final acceptance and egress controls pending.)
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
