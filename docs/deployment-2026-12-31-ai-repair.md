# 분산 처리와 AI 자동 수정 검증 (Distributed execution and AI repair) — 2026-12-31

[이전 기록 (Previous checkpoint)](deployment-2026-12-30-proxy-pilot.md) · [진행 현황 (Progress)](../PROGRESS.md)

**재개 지점 (Resume): 15-1 — RAG 지식 저장소 및 문서 디렉터리 설계 (Design the knowledge store and document layout).** 16단계 개발 계획 중 14단계까지 시연했다. 87.5%는 단계 수 기준이며 별도 보안 심사나 출시 승인을 뜻하지 않는다. (14 of 16 development milestones demonstrated. Security acceptance and release readiness are separate.)

## 1. 목적과 구성 (Goal and architecture)

Master에서 생성한 작업을 내부망으로 분배하고, 제한된 Python 함수의 실패 결과를 이용해 수정과 재검증을 자동화했다. (The controller distributed tasks and used failed tests to repair and revalidate a constrained Python function.)

- 네트워크 (Network): VMnet2에 Master, Security 및 Worker 5대를 연결했다. 호스트 어댑터와 DHCP는 해제했다. Worker 5대의 NAT 링크는 NO-CARRIER, IPv4/IPv6 기본 경로는 없었고 Master의 내부 SSH 연결은 모두 성공했다. Master와 Security는 NAT를 유지하고 IP 전달을 껐다. (All five workers had inactive NAT links, no default routes and working internal SSH. Master and Security retained NAT with forwarding disabled.)
- 공통 서비스 (Shared services): Security의 dnsmasq, chrony, Squid로 내부 DNS, 시간 동기화, 허용 HTTPS 통신을 제공했다. Worker의 Rocky 저장소 접근과 미허가 도메인 거부를 시험했다. (Internal DNS, NTP and proxy controls were tested with repository access and denied destinations.)
- 개발 환경 (Development): Master와 Worker 5대에 Python 3.12.16, Git 2.52.1, pip 23.3.2 및 가상환경을 구성했다. Master가 받은 Celery wheel 묶음의 체크섬을 검증하고 Worker에서 오프라인 설치했다. (Six development environments, with offline wheel distribution to workers.)

## 2. 분산 처리와 장애 조치 (Distributed processing and incident resolution)

| 단계 (Stage) | 구현 및 관측 결과 (Implementation and evidence) |
|---|---|
| 12 | Worker03-DB의 Valkey 8.1.13에 TLS와 인증을 적용했다. Celery 5.6.3, redis-py 8.2.1로 6대에서 연결했다. (Authenticated TLS from six nodes.) |
| 12-3 | Worker별 전용 큐로 보낸 작업의 호스트와 결과를 확인했다. FE 100, BE 400, DB 900, QA 1600, OPS 2500. (All five routed probes passed.) |
| 13-1 | Master의 LangGraph 1.3.6에서 첫 QA 실패를 모의하고 두 번째 시도에 완료했다. (Local retry simulation passed.) |
| 13-2 | FE 9, BE 16, DB 25를 병렬 수집한 뒤 합계 50을 QA에 전달했다. QA 2500, OPS 6250000을 수신했다. (Parallel fan-out, join and ordered follow-up passed.) |

**장애 (Incident):** systemd 203/EXEC. SELinux 감사 기록에서 init_t가 user_home_t인 Celery 실행 파일과 Python 심볼릭 링크에 접근할 때 거부된 것을 확인했다. 실행 명령만 바꾸는 방법으로는 해결되지 않았다. (Audit records confirmed denials for both home-directory entry points.)

**조치 (Resolution):** 운영 환경을 `/opt/nexus-forge/runtime`, 설정을 `/etc/nexus-forge`로 분리했다. Worker01 성공 후 4대로 확대했다. 관측 시점에 5대 모두 active/running, 재시작 0회, SELinux Enforcing이었다. (The dedicated runtime succeeded on one worker, then four more. Development changes require a separate runtime deployment.)

## 3. Codex와 원격 QA (Codex and remote QA)

- 14-1~2: Master에서 Codex CLI 0.180.0의 ChatGPT 로그인과 읽기 전용 응답을 확인했다. (Controller login and read-only response verified.)
- 14-3: LangGraph가 구조화된 응답에서 Python 함수를 받아 허용 AST와 비교한 뒤 저장했다. (Validated the generated function against an approved syntax tree.)
- 14-4: Master에서 Ansible로 Worker04-QA에 전달했고 양쪽에서 구조와 무결성을 확인했다. 원본 함수는 6/6 통과했다. (The original function passed all six remote cases.)
- 14-5: 별도 시험본의 상수를 31로 바꿔 실패를 유도했다. 원격 결과를 Codex에 전달한 뒤 1회 수정으로 32를 복원했다. 수정 한도는 2회였다. (A separate deliberately defective copy failed all cases. One of two allowed repair attempts restored the correct offset.)

| 입력 °C (Input) | 결함본 °F (Defective) | 수정 후 °F (Repaired) |
|---:|---:|---:|
| 0 | 31 | 32 |
| 100 | 211 | 212 |
| -40 | -41 | -40 |
| 25 | 76 | 77 |
| 36.5 | 96.7 | 97.7 |
| -100 | -149 | -148 |

[수정 함수 (Repaired function)](../examples/temperature/temperature_converter.py) · [회귀 시험 (Regression test)](../examples/temperature/test_temperature.py)

선택 실행 (Optional): 저장소 루트에서 Python 3으로 예제만 검증한다. 서버, 모델 및 인증 정보가 필요 없다. (Local example only. No cluster or credentials required.)

```bash
python3 -m unittest discover -s examples/temperature -v
```

## 4. 인수인계 (Handoff)

Master의 `~/nexus-forge/workflows/` 기준 서버 파일 목록 (Controller-side workflow inventory):

- `celery_bridge.py`, `distributed_workflow.py` — 작업 전송과 병렬 제어 (Dispatch and orchestration)
- `ai_development.py` — 코드 생성 및 정적 검증 (Generation and validation)
- `qa_validation.py` — 원본 파일 지정 및 원격 시험 (Remote test of a fixed artifact)
- `auto_repair.py` — 결함 주입, 원격 QA, 수정 및 재시험 (Defect injection and repair loop)

이 기록은 사용자가 공유한 실행 결과를 정리했다. 예제는 최종 출력에서 옮겼고 회귀 시험은 관측된 여섯 사례로 작성했다. 서버 파일 전체를 복제하지 않았다. (Based on reported runs. The function was transcribed and the tests recreated from the six cases. This is not a server backup.)

**한계 (Limits):** QA는 두 가지 허용 AST에 한정된다. 임의 코드 실행 격리, 실서비스 배포, 장애 복구 및 장기 운전은 검증하지 않았다. 공용 애플리케이션 계정의 권한 축소와 노드별 분리는 남아 있다. (Only two allowed syntax trees were tested. General code isolation, deployment, recovery, endurance and per-node least privilege remain open.)

**다음 작업 (Next):** 공개 가능한 예제 문서로 시작하고 수집 대상, 출처 및 외부 모델 전송 허용 범위를 먼저 정한다. 로컬 임베딩과 PostgreSQL/pgvector는 후보이며 설치하지 않았다. 이후 16단계에서 멀티 에이전트 통합을 진행한다. (Define corpus boundaries and provenance before ingestion. RAG and multi-agent integration remain pending.)
