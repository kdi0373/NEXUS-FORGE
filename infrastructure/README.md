# 인프라 관리 (Infrastructure Management)

## 2026-12-31 — 현재 상태 (Current status)

[2026-12-31 · 분산 처리 및 AI 자동 수정 (Distributed processing and AI repair)](../docs/deployment-2026-12-31-ai-repair.md)

## 이전 구성 기록 (Historical configuration, 2026-12-30)


기반 환경 (Platform): VMware Workstation 17.6 / Rocky Linux 10.3 / Ansible core 2.16.19.

마스터 (Master)의 `~/ansible`에서 inventory, playbooks, roles, logs, backup 디렉터리 관리 (Managed from the master using these directories). 워커 SSH 포트 (Worker SSH Port): 22222, 공개키 인증 (Public-key Authentication). 실제 서버 파일은 아직 Git에 동기화하지 않았다 (Actual server files have not been synchronized to Git).

전용 보안 VM 후보 사양 (Proposed Dedicated Security VM): 2 vCPU, 2GB RAM, 40GB disk, NIC 2개 (Two NICs). 기존 6대 네트워크 변경 전 Windows 가상 네트워크 및 대역 충돌 확인 필요 (Verify Windows virtual networks and subnet conflicts before migrating the six existing servers).
