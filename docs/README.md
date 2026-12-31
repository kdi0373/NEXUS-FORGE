# 구축 매뉴얼 (Deployment Guide)

## 작업 원칙 (Working Principles)
각 작업은 목적 (Purpose) → 필요성 (Necessity) → 원리 (Working Principle) → 실행 방법 (Implementation) → 결과 검증 (Verification) 순서로 기록한다. 명령마다 실행 서버 및 적용 대상 구분 (Identify execution host and target for every command). 변경 전 백업, 단일 노드 시험, 접속 검증, 순차 확대 (Backup before changes, single-node pilot, connectivity checks and phased rollout).

## 다음 작업 (Next Task)
[2026-12-31 · 분산 처리 및 AI 자동 수정 (Distributed processing and AI repair)](deployment-2026-12-31-ai-repair.md)

15-1 RAG 지식 저장소 및 문서 디렉터리 설계 (Design the knowledge store and document layout).

실제 서버 설정 및 실행 로그는 검토 후 민감정보를 제거하여 별도로 등록한다 (Review and sanitize actual configurations and execution logs before separate registration).

## 문서 작성 표준 (Documentation Standards)
한글 우선, 영문 괄호 병기 (Korean first, English in parentheses). 제목, 항목, 표 헤더, 설명, 구성도, 주석, 변경 이력 및 커밋 메시지에 적용 (Apply to titles, sections, table headers, descriptions, diagrams, comments, changelogs and commit messages). 파일명, 경로, 변수명, 함수명 및 실행 명령은 영문 원형 유지 (Preserve filenames, paths, identifiers and commands). 예: `docs: 문서 표준 적용 (Apply documentation standard)`.
