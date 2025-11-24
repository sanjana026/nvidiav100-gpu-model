FROM python:3.10

# Work inside /app inside the container
WORKDIR /app

# Copy everything from your folder into the container
COPY . .

# Install Python libraries your project uses

# Your FastAPI app uses port 8100
RUN pip install fastapi uvicorn faiss-cpu numpy requests beautifulsoup4

# Start backend: improved_app.py has FastAPI object called "app"
CMD ["uvicorn", "improved_app:app", "--host", "0.0.0.0", "--port", "8100"]
