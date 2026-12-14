# 구축 매뉴얼 (Deployment Guide)

## 작업 원칙 (Working Principles)
각 작업은 목적 (Purpose) → 필요성 (Necessity) → 원리 (Working Principle) → 실행 방법 (Implementation) → 결과 검증 (Verification) 순서로 기록한다. 명령마다 실행 서버 및 적용 대상 구분 (Identify execution host and target for every command). 변경 전 백업, 단일 노드 시험, 접속 검증, 순차 확대 (Backup before changes, single-node pilot, connectivity checks and phased rollout).

## 다음 작업 (Next Task)
Windows Virtual Network Editor 및 PowerShell 네트워크 조회 (Inspect Windows virtual networks). VMnet2와 후보 대역 충돌 확인 전 기존 서버 IP 변경 금지 (Do not change existing IPs until candidate subnet conflicts are checked).

실제 서버 설정 및 실행 로그는 검토 후 민감정보를 제거하여 별도로 등록한다 (Review and sanitize actual configurations and execution logs before separate registration).

## 문서 작성 표준 (Documentation Standards)
한글 우선, 영문 괄호 병기 (Korean first, English in parentheses). 제목, 항목, 표 헤더, 설명, 구성도, 주석, 변경 이력 및 커밋 메시지에 적용 (Apply to titles, sections, table headers, descriptions, diagrams, comments, changelogs and commit messages). 파일명, 경로, 변수명, 함수명 및 실행 명령은 영문 원형 유지 (Preserve filenames, paths, identifiers and commands). 예: `docs: 문서 표준 적용 (Apply documentation standard)`.
