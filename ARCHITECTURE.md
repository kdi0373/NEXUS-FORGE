# 시스템 아키텍처 (System Architecture)

## 현재 환경 (Current Environment)
VMware NAT VMnet8, 192.168.146.0/24. 마스터 (Master) .10, 워커 (Workers) 01~05 .20/.30/.40/.50/.60. 역할 (Roles): PM, FE, BE, DB, QA, OPS 순서 (respectively).

## 목표 환경 — 미구축 (Target Environment — Not Deployed)
전용 보안 VM (Dedicated Security VM) 추가. 외부망 (External Network) VMnet8, 내부 개발망 (Internal Development Network) Host-only VMnet2, 후보 대역 (Candidate Subnet) 192.168.147.0/24. 보안 서버 외부/내부 주소 (Security External/Internal IP): 192.168.146.70 / 192.168.147.254. 개발 노드는 마지막 옥텟을 유지하여 .147 대역으로 이관 예정 (Development nodes will retain their last octets when migrating to the .147 subnet). Windows 관리 주소 후보 (Candidate Management IP): 192.168.147.1. 대역 충돌 및 DHCP 확인 후 확정 (Finalize after subnet conflict and DHCP checks).

```mermaid
flowchart TD
 I["인터넷 (Internet)"] --> NAT["외부망 (VMnet8 NAT)"]
 NAT --> S["보안 서버 (Security / Squid)"]
 S --> LAN["개발망 (VMnet2)"]
 LAN --> M["총괄 (Master PM)"]
 LAN --> FE["프런트엔드 (Worker01 FE)"]
 LAN --> BE["백엔드 (Worker02 BE)"]
 LAN --> DB["데이터베이스 (Worker03 DB)"]
 LAN --> QA["품질 검증 (Worker04 QA)"]
 LAN --> OPS["운영 관리 (Worker05 OPS)"]
```
일반 IP 포워딩 차단 및 승인 프록시 통신만 허용하는 목표 설계 (Target design: block general IP forwarding and allow approved proxy traffic only). Windows 인터넷 연결 공유 (ICS) 및 우회 경로 점검 필요 (Bypass paths require verification).
