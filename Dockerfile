FROM python:3.10

WORKDIR /app

# use a longer timeout so large packages don't fail on slow networks
ENV PIP_DEFAULT_TIMEOUT=100

# upgrade pip to the latest stable release before installing requirements
RUN pip install --upgrade pip

# copy only requirements first for better caching
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# copy app source
COPY cafe-management/ ./cafe-management/

WORKDIR /app/cafe-management
EXPOSE 5000
CMD ["python", "app.py"]

