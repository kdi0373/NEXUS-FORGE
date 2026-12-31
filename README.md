# NEXUS FORGE

**보안 기반 분산형 AI 개발 플랫폼 (Secure Distributed AI Development Platform)**

> 하나의 목표, 다수의 에이전트, 설계부터 보안까지. (One Vision. Multiple Agents. Secure by Design.)

보안 우선 멀티 에이전트 분산 소프트웨어 개발 플랫폼 (Security-first multi-agent distributed software development platform).

- 계획 버전 (Planned Version): `v0.4.0-dev` — 태그 미생성 (Not tagged)
- 기반 기술 (Technology Stack): VMware Workstation 17.6, Rocky Linux 10.3, Ansible
- 현재 환경 (Current Environment): 마스터 1대, 워커 5대, 전용 보안 서버 1대 기동 확인 (1 master, 5 workers and 1 dedicated security node observed running)
- 보안 구성 (Security Configuration): 7/7대 SSH 강화 설정 적용; Master 신규 연결 X11/Remote 거부 확인, 다른 개별 런타임 시험 일부 보류 (7/7 hardened; controller fresh-session X11/remote denial verified, some other runtime tests pending)
- Worker 5대 내부망 이관 및 NAT 링크 해제 확인 (Five workers migrated to internal networking with NAT links down)
- [2026-12-31 · 분산 처리 및 AI 자동 수정 (Distributed processing and AI repair)](docs/deployment-2026-12-31-ai-repair.md)

개발 계획 14/16단계(87.5%) 시연 완료. Worker 5대 분산 처리와 Codex 자동 수정 후 원격 QA 6/6 통과. 다음 작업은 15-1 RAG 지식 저장소 및 문서 디렉터리 설계 (Design the knowledge store and document layout). (Five workers verified. One repair passed all six remote cases.)
- 이전 구축 기준 (Historical Deployment Baseline, 2026-12-14): 19/21 (90.5%); 단계 20 (Stage 20) 4/10 (40%)

## 문서 (Documentation)

- [시스템 아키텍처 (System Architecture)](ARCHITECTURE.md)
- [진행 현황 (Progress)](PROGRESS.md)
- [개발 로드맵 (Roadmap)](ROADMAP.md)
- [변경 이력 (Changelog)](CHANGELOG.md)
- [보안 정책 (Security Policy)](SECURITY.md)
- [인프라 관리 (Infrastructure)](infrastructure/README.md)
- [구축 매뉴얼 (Deployment Guide)](docs/README.md)
- [이전 외부 통신 파일럿 (Latest Egress Pilot) — 2026-12-30](docs/deployment-2026-12-30-proxy-pilot.md)
- [당일 선행 보안 체크포인트 (Earlier Security Checkpoint) — 2026-12-30](docs/deployment-2026-12-30-security-checkpoint.md)
- [이전 보안 체크포인트 (Previous Security Checkpoint) — 2026-12-29](docs/deployment-2026-12-29-security-checkpoint.md)

서버 원본 전체 동기화 및 최종 보안 승인은 보류 중이다. (Full server synchronization and security acceptance remain pending.)
