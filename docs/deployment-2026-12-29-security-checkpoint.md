# Security deployment checkpoint — 2026-12-29 (KST)

Status: paused at a safe operational checkpoint; SEC-06 is not complete.

## Completed and verified
- SSH forwarding hardening applied individually to five workers and the security node (6/7 nodes). Fresh administrative access and direct TCP, remote TCP and agent-forwarding denial tests passed on these nodes.
- Worker pilot and sequential rollout completed. A scheduled rollback actually restored the previous configuration on one worker after host sleep delayed execution. Reapplication and verification succeeded; worker rollback timers were explicitly stopped. Security-node timer was absent at inspection; explicit cancellation was not established.
- Integrated remote audit confirmed candidate configuration, effective policies, backup integrity (198 checks), socket restrictions and critical services on six nodes. Two nodes failed the NTP synchronization criterion, so integrated acceptance remains 4/6. Subsequent time audit showed all seven synchronized at that observation.
- Host event logs showed automatic sleep intervals and correlated guest clock jumps. AC automatic standby and hybrid sleep were disabled after power-policy backup; battery settings retained. No reboot performed.
- Windows time-service configuration backed up; all six SHA-256 checks passed. Rediscovery/resync succeeded, leap indicator 0, stratum 5, error 0. Subsequent measurements still showed roughly 0.61 s offset and intermittent response timeouts.

## NTP comparison
| Source | Successful samples | Approximate mean offset |
|---|---:|---:|
| Microsoft | 8/10 | -613 ms |
| Google | 10/10 | -614 ms |
| Cloudflare | 10/10 | -614 ms |
| Korean NTP pool | 10/10 | -615 ms |

Short tests suggest a source/path-specific response issue and common host clock offset; exact cause and long-term stability remain unverified. Proposed primary Cloudflare and fallback Korean pool configuration has NOT been applied. Existing Windows time source remains unchanged.

## Progress at pause
| Workstream | Completed |
|---|---:|
| AC sleep mitigation | 5/5 (100%) |
| Windows NTP remediation | 3/4 (75%) |
| Individual SSH forwarding deployment | 6/7 (85.7%) |
| Integrated remote acceptance | 4/6 (66.7%) |
| SEC-06 step 07 | 6/7 (85.7%) |
| SEC-06 | 6/10 (60%) |
| Current security roadmap | 5/14 (35.7%) |

## Resume sequence
1. Review and apply proposed Windows NTP source change (07-07-B-02-D-02); verify synchronization and measured offset. Preserve rollback capability.
2. Verify host/guest time stability beyond the former idle timeout; inspect sleep and clock-change events.
3. Repeat integrated remote acceptance without unnecessary reapplication.
4. Harden controller SSH last, with timed rollback and independent fresh administrative access verification.
5. Complete remaining forwarding tests and integrated validation; record final SEC-06 result.

## Limitations
No long-duration or reboot persistence test yet. Actual Unix-socket/tunnel-device denial tests and pre-existing session review remain pending. Backup restoration was demonstrated on one worker only; Windows backup restoration not tested. Outbound allowlisting remains unimplemented. AI execution automation remains paused pending security completion. This is a public-safe deployment summary based on operator-provided outputs, not a source-code synchronization or independent live audit. Private addresses, credentials, raw logs, key material and detailed access-control configuration are intentionally omitted.
