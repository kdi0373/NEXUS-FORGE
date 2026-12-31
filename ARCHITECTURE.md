# 시스템 아키텍처 (System Architecture)

## 2026-12-31 — 현재 상태 (Current status)

Master (LangGraph + Codex) → Valkey TLS → Celery Worker × 5. 코드 시험은 Master에서 Ansible로 QA에 전달했다. (Separate Ansible path for remote code tests.)

[2026-12-31 · 분산 처리 및 AI 자동 수정 (Distributed processing and AI repair)](docs/deployment-2026-12-31-ai-repair.md)


## 이전 환경 — 2026-12-30 (Historical environment)
- VMware Workstation, Rocky Linux 10.3, Master 1대·Worker 5대(FE/BE/DB/QA/OPS)·Security 1대.
- 기존 외부망 VMnet8 NAT: 관리 및 인터넷 경로를 현재 유지한다. (Existing management and internet paths remain.)
- 신규 내부망 VMnet2 Host-only: DHCP 꺼짐, Windows 가상 어댑터 연결. Security와 Worker01에 두 번째 NIC와 고정 IPv4 연결 프로필이 적용됐다. Master 내부 카드 미인식, 나머지 Worker 이관 전. (Internal network configured on Security and Worker01; controller and remaining workers pending.)
- Security Squid TCP3128: 로컬 및 내부 리스너, Worker01 출발지 제한, GitHub HTTPS 허용/미허가 호스트 거부 시험 성공. (Restricted proxy pilot passed.)
- 직접 NAT 우회가 가능한 과도기이며 전체 격리/강제 egress 환경이 아님. (Transitional topology; direct NAT is not yet blocked.)

```mermaid
flowchart TD
 I["인터넷 (Internet)"] --- NAT["기존 외부망 VMnet8 NAT"]
 NAT --- S["Security / Squid"]
 NAT --- W["Worker01 FE"]
 NAT --- M["Master 및 기타 Worker"]
 S --- LAN["새 내부망 VMnet2 Host-only"]
 LAN --- W
 H["Windows 관리 호스트"] --- LAN
```

## 당시 목표 환경 — 부분 구축, 강제 제어 미완료 (Target Environment — Partly Deployed)

```mermaid
flowchart TD
 I["인터넷 (Internet)"] --- NAT["외부망 (VMnet8 NAT)"]
 NAT --- S["보안 서버 (Security / Squid)"]
 S --- LAN["개발망 (VMnet2)"]
 LAN --- M["총괄 (Master PM)"]
 LAN --- FE["프런트엔드 (Worker01 FE)"]
 LAN --- BE["백엔드 (Worker02 BE)"]
 LAN --- DB["데이터베이스 (Worker03 DB)"]
 LAN --- QA["품질 검증 (Worker04 QA)"]
 LAN --- OPS["운영 관리 (Worker05 OPS)"]
```

일반 IP 포워딩 및 직접 인터넷 우회 차단, 승인 프록시 통신, DNS/NTP/저장소 통제, Windows ICS 및 호스트 경로 점검은 후속 작업이다. 내부 주소 상세는 공개 문서에 새로 기록하지 않는다. (General forwarding/direct internet bypass controls, approved proxy paths, DNS/NTP/repository controls and Windows host routing/ICS verification remain pending.)

[자세한 파일럿 결과 및 재개 지점 (Pilot and resume point)](docs/deployment-2026-12-30-proxy-pilot.md)
