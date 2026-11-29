# 1. Python තියෙන කුඩා Linux OS පරිසරයක් පදනම විදිහට ගන්නවා
FROM python:3.11-slim
# 2. Container එක ඇතුලේ අපේ වැඩ කරන folder එක හදනවා
WORKDIR /app
# 3. අපේ app.py එක Container එක ඇතුලට දානවා
COPY app.py .
# 4. Port 5000 එක එලියට දෙනවා
EXPOSE 5000
# 5. App එක run කරන command එක
CMD ["python", "app.py"]