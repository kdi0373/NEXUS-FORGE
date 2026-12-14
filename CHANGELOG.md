# 변경 이력 (Changelog)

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
