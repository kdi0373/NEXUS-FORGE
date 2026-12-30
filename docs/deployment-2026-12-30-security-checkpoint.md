# 보안 구축 체크포인트 (Security Deployment Checkpoint) — 2026-12-30 (KST)

> 상태: SEC-06 단계 08까지 확정. 전체 7대의 SSH 포워딩 관련 설정 적용을 확인했으나 단계 09의 실제 차단 시험 일부가 남아 있다. 이 문서는 최종 보안 승인 또는 릴리스가 아니다.
>
> Status: SEC-06 through step 08 finalized; hardening configuration applied on all seven nodes. Some runtime denial tests in step 09 remain pending. This is not a final security acceptance or release.

**정정/후속 기록 (Correction and follow-up):** 17:16 KST 독립 신규 SSH 연결을 확보한 후 X11 및 Remote 거부를 실증했다. 16:41의 접속은 16:16에 생성된 기존 세션이었다. 아래는 당일 선행 시점의 기록이며 최신 상태는 [외부 통신 파일럿 체크포인트](deployment-2026-12-30-proxy-pilot.md)를 참조한다. (The 16:41 session was pre-existing; a fresh session at 17:16 demonstrated X11/remote rejection. The later checkpoint supersedes this earlier snapshot.)

이전 기록 (Previous checkpoint): [2026-12-29](deployment-2026-12-29-security-checkpoint.md).

## 1. 작업 목적 및 필요성 (Purpose and Necessity)

- Windows 호스트 절전으로 인한 게스트 시간 점프 및 지연된 롤백 문제를 완화하고, 재기동 후 관리 환경을 복구한다. (Mitigate host-sleep-related guest clock jumps and delayed rollbacks; restore administration after reboot.)
- 기존 원격 노드 보안 설정의 유지 여부를 확인하고 중앙 관리 서버를 마지막으로 강화한다. (Verify persistence on remote nodes and harden the controller last.)
- 기존 인증 체계를 유지하며, 실증한 항목과 설정 검사만 수행한 항목을 구분한다. (Preserve existing authentication and distinguish empirical tests from configuration checks.)

## 2. 작업 원리 및 실행 범위 (Working Principle and Scope)

- Windows 호스트에서 AC 전원 절전 정책 유지 여부와 시간 서비스 상태를 점검했다. (Checked persistent AC sleep settings and host time service.)
- 중앙 관리 서버에서 Ansible을 사용해 Linux 전체 7대를 조회하고, 원격 노드의 보안 설정을 재검증했다. (Used Ansible from the controller to inspect seven Linux nodes and revalidate remote-node policies.)
- 중앙 관리 서버에서는 기존 백업과 후보 설정 검증, 복구 스크립트 생성, systemd 실행 환경에서의 복구 사전 검사, 시간 제한 롤백 등록, 설정 교체 및 SSH reload, 독립 관리 접속 시험, 롤백 해제 순으로 작업했다. (Validated the existing backup and candidate, prepared and preflighted rollback under systemd, armed a timed rollback, installed and reloaded the configuration, tested management access, and disarmed rollback.)
- 인증키, SSH 인증 방식, 서비스 포트 및 기존 파일 메타데이터를 유지했다. (Preserved keys, authentication method, service port and existing configuration file metadata.)

## 3. Windows 전원 및 NTP (Windows AC Power and NTP)

| 항목 (Item) | 확인 결과 (Observed result) |
|---|---|
| AC 자동 절전 및 하이브리드 절전 (AC standby and hybrid sleep) | 재부팅 이후 비활성 상태 유지 (Disabled settings persisted after reboot) |
| DC 설정 (Battery settings) | 변경하지 않음 (Unchanged) |
| 실행 VM 수 (Running VMs) | 7/7 |
| Windows NTP 기본/예비 서버 (Primary/fallback) | Cloudflare / Korean NTP pool |
| 수동 동기화 (Manual synchronization) | 성공, 16:04:33 KST (Successful) |
| 후속 자동 동기화 (Subsequent automatic synchronization) | 성공, 16:21:37 KST (Successful) |
| 16:31 상태 (Status at 16:31 KST) | Leap 0, Stratum 4, last error 0, two active peers |
| 단기 응답 시험 (Short response test) | 5/5, mean measured offset approximately −377 ms |
| 관리 목표 (Local project target) | 절대 측정 오차 100 ms 이내 목표 미달 (100 ms target not yet met) |

Windows NTP 원본 설정은 변경 전 백업과 체크섬으로 검증했다. 단일 후속 자동 동기화와 단기 응답 시험은 장기 안정성을 보장하지 않는다. (Original Windows NTP configuration was backed up and checksum-verified; one automatic update and a short response test do not establish long-term stability.)

## 4. Linux 클러스터 재검증 (Linux Cluster Revalidation)

| 항목 (Item) | 확인 결과 (Observed result) |
|---|---|
| 16:18 Ansible 연결 (Ansible connectivity) | 7/7 pong |
| 16:19 NTP 동기화 (NTP synchronization) | 7/7 synchronized; all chronyd active/enabled |
| NTP 상태 (NTP state) | All Stratum 2, Leap Normal, Reach 377 |
| Chrony System time (absolute estimates) | Maximum approximately 0.1825 ms across seven nodes |
| 시스템 상태 (System state) | 7/7 running; no failed units in the sampled audit |
| 이번 부팅의 chronyd 점검 로그 (Sampled current-boot chronyd logs) | No further time-jump message observed |
| VMware 주기적 시간 동기화 (VMware periodic time sync) | Disabled on all seven |
| 16:27 원격 노드 SSH 재검증 (Remote-node SSH recheck) | 6/6 syntax and effective forwarding/GSSAPI policy checks passed; no active rollback units |

Chrony 수치는 추정값이며 절대 시간 정확도를 독립적으로 보증하지 않는다. 중앙 서버가 Ansible 로컬 연결 방식인 경우 그 서버의 pong은 SSH 인증 시험이 아니다. 별도 Windows 신규 SSH 접속은 후속 체크포인트에서 검증했다. (Chrony values are estimates, not independent guarantees of absolute clock accuracy. The controller's local Ansible pong, where applicable, is not an SSH authentication test; fresh Windows SSH access was verified at the later checkpoint.)

12월 29일 Worker 및 Security 실제 포워딩 시험 기록은 이전 체크포인트를 참조한다. 오늘은 중복 재적용 없이 재부팅 후 설정 유지 여부를 확인했다. (See the previous checkpoint for runtime forwarding tests on workers and the security node. Today's recheck verified retained settings without needless reapplication.)

## 5. 중앙 관리 서버 SSH 보안 강화 (Controller SSH Hardening)

| 단계 (Step) | 결과 (Result) |
|---|---|
| 08-01 기존 설정 조사 (Baseline audit) | Pass |
| 08-02 기존 백업/후보 검증 (Existing backup and candidate verification) | Checksums, dependency comparison, syntax, global and representative connection policies passed; unrelated effective-policy changes none |
| 08-03 자동 복구 준비 (Rollback preparation) | Root-only script, checksum manifest, syntax and check-only validation passed |
| 08-04 타이머 등록 (Rollback timer) | 60-minute transient timer armed after systemd-context check-only preflight; 16:39 KST |
| 08-05 설정 적용 (Configuration application) | Candidate installed, SSH reload succeeded, main process unchanged, original ownership/mode and SELinux context preserved |
| 08-06 관리 접속 시험 (Management access test) | 16:41 KST management session, controller sudo and Ansible connectivity and sudo on all six remote nodes passed; later corrected: the management connection was pre-existing, not fresh |
| 08-07 타이머 해제 (Disarm) | 16:55:12 KST, timer and service inactive/not found; hardened configuration retained, SSH active, main process unchanged, SELinux Enforcing |

포워딩 및 GSSAPI 관련 강화 정책은 모든 서버의 유효 설정에서 확인했다. 중앙 서버의 실제 TCP 및 Agent 포워딩 거부 시험은 필요한 인증된 시험 세션을 확보하지 못해 수행하지 않았다. 인증 실패나 시험용 수신 포트가 비어 있는 현상을 포워딩 거부 성공으로 계산하지 않는다. 기존 인증 정책은 시험을 위해 완화하지 않았다. 관리 연결과 설정 검증 성공을 근거로 자동 복구 타이머를 해제했으며, 차단 시험은 별도로 보류했다. (All nodes passed effective forwarding/GSSAPI policy checks. Controller runtime TCP and agent denial tests were not executed because an authenticated test session was unavailable. Authentication rejection or an unused listening port is not proof of forwarding denial. The authentication policy was not weakened. The rollback timer was disarmed based on successful management and configuration checks, with runtime denial testing explicitly deferred.)

## 6. 진행률 (Progress)

| 작업 (Workstream) | 현황 (Status) |
|---|---|
| SSH 보안 설정 적용 및 확정 (SSH configuration applied/finalized) | 7/7 (100%) |
| 원격 노드 재부팅 이후 간소화된 정책 검증 (Remote-node post-reboot policy recheck) | 6/6 |
| Windows NTP 복구 및 최초 후속 자동 동기화 (Windows NTP recovery and first automatic update) | 확인 완료, 장기 관찰 필요 (Verified once; monitor) |
| 중앙 서버 실제 포워딩 거부 시험 (Controller runtime forwarding denial) | Pending |
| SEC-06 | 8/10 sequential gates (80%); final acceptance pending |
| 현행 보안 로드맵 (Current security roadmap) | 5/14 complete (35.7%); SEC-06 in progress |

기존 21단계 집계와 별도의 현행 보안 로드맵 및 SEC-06 세부 단계 지표를 혼용하지 않는다. 비율은 단계 수 기준이며 작업 시간이나 보안 수준의 정량적 보증이 아니다. (These are separate stage-count metrics, not effort or security assurance scores.)

## 7. 다음 작업 (Next Steps)

1. 중앙 서버 실제 TCP local/direct, remote 및 agent forwarding 거부 시험을 이미 허용된 인증 경로에서 수행한다. X11/StreamLocal/tunnel-device의 실제 시험 범위를 별도 확인한다. (Perform authenticated runtime denial tests; separately review X11, StreamLocal and tunnel-device test coverage.)
2. 기존 세션에 남은 포워딩 가능성 및 중앙 서버 재부팅 이후 정책 지속성을 확인한다. (Review pre-existing sessions and controller policy persistence after reboot.)
3. Windows NTP 자동 동기화 반복 성공 및 시간 오차 감소를 장기 관찰한다. (Monitor repeated automatic synchronization and offset improvement.)
4. SEC-06 최종 승인 후 외부 통신 통제/우회 차단 설계와 시험을 진행하고, 이후 분산 AI 실행 환경을 재개한다. (Complete SEC-06 acceptance, then proceed with egress controls and later resume distributed AI execution.)
5. 최종 검증 결과를 별도 문서에 등록한다. 이 체크포인트 등록 자체로 단계 09 또는 최종 승인 단계 10을 완료 처리하지 않는다. (Record final results separately; this checkpoint itself does not close steps 09 or 10.)

## 8. 제한 및 공개 정책 (Limitations and Publication Policy)

운영자가 공유한 명령 결과를 근거로 한 공개용 요약이며 독립 실서버 감사나 서버 소스 동기화가 아니다. 중앙 서버의 실제 롤백 실행은 사전 검증만 실시했으며 실제 복원 성공은 입증하지 않았다. 이전 Worker의 실제 복구 결과는 12월 29일 기록에 남아 있다. Windows NTP 설정 복원은 미시험이다. 외부 통신 허용목록 및 우회 차단은 미완료다. 내부 주소, 키 자료, 인증정보, 로컬 백업 경로, 원본 운영 로그 및 세부 접근 제어 구성은 공개하지 않는다. (Operator-reported public-safe summary, not an independent live audit or source synchronization. Controller rollback was preflighted, not executed. Prior live worker recovery is recorded on December 29. Windows restoration and egress allowlisting/bypass prevention remain untested or incomplete. Private addresses, key material, credentials, local backup paths, raw operating logs and detailed access-control configuration are omitted.)
