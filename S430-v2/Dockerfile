# Lightweight reproducible environment for running tests with Playwright
# Uses Playwright base image to ensure browsers are installed.
FROM mcr.microsoft.com/playwright/python:1.40.0-focal

WORKDIR /workspace
# Copy repo into container
COPY . /workspace

# Install Python dependencies
RUN python -m pip install --upgrade pip && \
    pip install -r Project_A_Incompatible/requirements.txt && \
    pip install -r Project_B_Fixed/requirements.txt

# Install Playwright browsers
RUN python -m playwright install

# Expose default ports used by servers
EXPOSE 8000 8001

CMD ["/bin/bash"]
