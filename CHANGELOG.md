# 변경 이력

## 2026-12-14
- SSH Agent 단일 systemd 사용자 서비스 및 재부팅 후 키 등록 검증.
- 전체 6대 SSH 공개키 전용 인증 검증 완료.
- 외부 통신 사전 조사 및 설정 백업, 체크섬 검증, 복원 데이터 시험 완료.
- Worker05 프록시 계획을 전용 Security VM 추가 방식으로 변경 결정.
- GitHub 초기 프로젝트 문서 등록.

## 이전 구축
- VMware/Rocky Linux 6대 구성, 고정 IP, Ansible 관리 환경 구축.
- machine-id 및 SSH host key 고유화, SSH 22222 및 접근 제한 적용.
