# 시스템 아키텍처

## 현재 환경
VMware NAT VMnet8, 192.168.146.0/24. Master .10, Worker01~05 .20/.30/.40/.50/.60. 역할은 PM, FE, BE, DB, QA, OPS 순서.

## 목표 환경 (미구축)
전용 Security VM 추가. 외부 VMnet8 및 내부 Host-only VMnet2 (후보 192.168.147.0/24). Security 외부 .146.70, 내부 .147.254; 개발 노드는 기존 마지막 옥텟을 유지하여 .147 대역으로 이관 예정. Windows 관리 .147.1 후보. 대역 충돌 및 DHCP 확인 후 확정.

```mermaid
flowchart TD
 Internet --> NAT[VMnet8 NAT]
 NAT --> S[Security / Squid]
 S --> LAN[VMnet2 개발망]
 LAN --> M[Master PM]
 LAN --> FE[Worker01 FE]
 LAN --> BE[Worker02 BE]
 LAN --> DB[Worker03 DB]
 LAN --> QA[Worker04 QA]
 LAN --> OPS[Worker05 OPS]
```
일반 IP 포워딩 차단, 승인 프록시 통신만 허용하는 목표 설계. Windows ICS 및 우회 경로 점검 필요.
