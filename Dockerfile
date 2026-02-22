FROM python:3.10

WORKDIR /app

# copy only requirements first for better caching
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# copy app source
COPY cafe-management/ ./cafe-management/

WORKDIR /app/cafe-management
EXPOSE 5000
CMD ["python", "app.py"]

