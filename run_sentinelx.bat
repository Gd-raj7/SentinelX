@echo off
echo Starting SentinelX Backend...
start cmd /k python C:\SENTINELX\backend\api\server.py
timeout /t 3

echo Starting Attack Simulator...
start cmd /k python C:\SENTINELX\backend\live_attack_demo.py

echo Opening Dashboard...
start C:\SENTINELX\frontend\index.html