# ── Use a slim Python image to keep final size < 200 MB ──────────────────────
FROM python:3.11-slim

# ── Metadata ──────────────────────────────────────────────────────────────────
LABEL maintainer="student"
LABEL description="Word-count analysis container for Docker project"

# ── Create required directories ───────────────────────────────────────────────
RUN mkdir -p /home/data/output

# ── Copy text files into the image ────────────────────────────────────────────
COPY data/IF.txt                      /home/data/IF.txt
COPY data/AlwaysRememberUsThisWay.txt /home/data/AlwaysRememberUsThisWay.txt

# ── Copy the processing script ────────────────────────────────────────────────
COPY scripts/process.py /home/scripts/process.py

# ── Run the script when the container starts ──────────────────────────────────
CMD ["python", "/home/scripts/process.py"]
