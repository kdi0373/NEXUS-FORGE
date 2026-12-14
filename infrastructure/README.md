# 인프라 관리

VMware Workstation 17.6 / Rocky Linux 10.3 / Ansible core 2.16.19.

Master에서 `~/ansible` 관리. inventory, playbooks, roles, logs, backup 디렉터리 사용. Worker 접속 포트 22222, 공개키 인증. 실제 서버 파일은 아직 Git에 동기화하지 않았다.

전용 Security VM 후보 사양: 2 vCPU, 2GB RAM, 40GB disk, NIC 2개. 기존 6대의 네트워크 변경 전 Windows 가상 네트워크와 대역 충돌 확인 필요.
