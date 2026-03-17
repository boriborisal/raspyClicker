# Click Counter 

라즈베리파이에서 Flask로 만든 클릭 카운터 웹앱

## 프로젝트 개요

버튼을 누르면 숫자가 올라가는 심플한 웹페이지.  
라즈베리파이에서 실행되며, 같은 네트워크의 어떤 기기에서든 브라우저로 접속 가능.  
systemd 서비스로 등록되어 부팅 시 자동으로 실행됨.

## 기술 스택

- Python 3
- Flask
- systemd

## 설치 및 실행

### 1. 가상환경 설정

```bash
python3 -m venv venv
source venv/bin/activate
pip install flask
```

### 2. 서버 실행

```bash
python app.py
```

브라우저에서 `http://라즈베리파이IP:5000` 접속

### 3. 부팅 시 자동 실행 설정 (systemd)

서비스 파일 생성:

```bash
sudo nano /etc/systemd/system/click-counter.service
```

내용:

```
[Unit]
Description=Click Counter Web App
After=network.target

[Service]
User=binu
WorkingDirectory=/home/binu
ExecStart=/home/binu/venv/bin/python /home/binu/app.py
Restart=always

[Install]
WantedBy=multi-user.target
```

서비스 등록 및 시작:

```bash
sudo systemctl enable click-counter
sudo systemctl start click-counter
```

## 서비스 관리

```bash
sudo systemctl status click-counter   # 상태 확인
sudo systemctl stop click-counter     # 중지
sudo systemctl restart click-counter  # 재시작
```

## 참고

- 같은 와이파이 네트워크에서만 접속 가능
- 외부 네트워크에서 접속하려면 포트포워딩 또는 ngrok 설정 필요

## 구조

- 전원 ON → systemd가 켜지면서 등록된 서비스 목록 확인
- systemd → click-counter 서비스 발견하고 자동 실행
- Flask 앱 → venv 안의 Python으로 실행되면서 5000번 포트로 대기
- 브라우저 → 같은 와이파이에서 IP:5000 접속하면 요청 보냄
- Flask → 요청 받아서 HTML 페이지 돌려줌, 버튼 클릭하면 /click 으로 POST 요청 → 숫자 +1 → 응답

