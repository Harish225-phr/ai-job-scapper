#!/usr/bin/env bash

# Install system dependencies for Chromium/Chrome on Ubuntu
apt-get update
apt-get install -y \
    chromium-browser \
    chromium-chromedriver \
    libgtk-3-0 \
    libxss1 \
    libappindicator1 \
    libindicator7 \
    libnss3 \
    xdg-utils \
    fonts-liberation \
    libappindicator3-1 \
    libxss1 \
    lsb-release \
    xdg-utils \
    wget

echo "System dependencies installed successfully"
