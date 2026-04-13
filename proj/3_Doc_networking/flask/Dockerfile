
#pull the base image
from python:3.11.15-slim

#set the working directory in the image
WORKDIR /app

#copy the current directory contents into the container at /app
COPY . .

#install dependencies   
RUN pip install --no-cache-dir -r requirements.txt



CMD ["python3", "app.py"]
