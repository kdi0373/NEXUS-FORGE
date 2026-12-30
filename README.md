# NEXUS FORGE

**보안 기반 분산형 AI 개발 플랫폼 (Secure Distributed AI Development Platform)**

> 하나의 목표, 다수의 에이전트, 설계부터 보안까지. (One Vision. Multiple Agents. Secure by Design.)

보안 우선 멀티 에이전트 분산 소프트웨어 개발 플랫폼 (Security-first multi-agent distributed software development platform).

- 계획 버전 (Planned Version): `v0.4.0-dev` — 태그 미생성 (Not tagged)
- 기반 기술 (Technology Stack): VMware Workstation 17.6, Rocky Linux 10.3, Ansible
- 현재 환경 (Current Environment): 마스터 1대, 워커 5대, 전용 보안 서버 1대 기동 확인 (1 master, 5 workers and 1 dedicated security node observed running)
- 보안 구성 (Security Configuration): 7/7대 SSH 강화 설정 적용; Master 신규 연결 X11/Remote 거부 확인, 다른 개별 런타임 시험 일부 보류 (7/7 hardened; controller fresh-session X11/remote denial verified, some other runtime tests pending)
- 외부 통신 파일럿 (Egress Pilot): Security Squid 6.10 및 Worker01 내부망 프록시 연동 성공 — CONNECT 200/403; 직접 NAT 차단 미완료 (Proxy permit/deny verified; direct NAT enforcement pending)
- 현행 보안 진행률 (Current Security Progress): 5/14 (35.7%); SEC-06 8/10 (80%); 외부 통신 제어 미완료 (Egress controls pending)
- 이전 구축 기준 (Historical Deployment Baseline, 2026-12-14): 19/21 (90.5%); 단계 20 (Stage 20) 4/10 (40%)

## 문서 (Documentation)

- [시스템 아키텍처 (System Architecture)](ARCHITECTURE.md)
- [진행 현황 (Progress)](PROGRESS.md)
- [개발 로드맵 (Roadmap)](ROADMAP.md)
- [변경 이력 (Changelog)](CHANGELOG.md)
- [보안 정책 (Security Policy)](SECURITY.md)
- [인프라 관리 (Infrastructure)](infrastructure/README.md)
- [구축 매뉴얼 (Deployment Guide)](docs/README.md)
- [최신 외부 통신 파일럿 (Latest Egress Pilot) — 2026-12-30](docs/deployment-2026-12-30-proxy-pilot.md)
- [당일 선행 보안 체크포인트 (Earlier Security Checkpoint) — 2026-12-30](docs/deployment-2026-12-30-security-checkpoint.md)
- [이전 보안 체크포인트 (Previous Security Checkpoint) — 2026-12-29](docs/deployment-2026-12-29-security-checkpoint.md)

2026-12-30까지 공유된 작업 결과 기준이며 실제 서버 소스는 아직 동기화하지 않았다. 단계 진행률은 작업량 또는 보안 수준의 보증이 아니며 최종 SEC-06 승인은 보류 중이다. (Based on reported results through 2026-12-30; actual server source files have not been synchronized. Stage counts do not measure effort or security assurance; final SEC-06 acceptance remains pending.)
