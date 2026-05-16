#!/bin/bash

echo "Starting Checkmarx Exercise"

git clone https://github.com/YOUR_USERNAME/checkmarx-professional-services-exercise.git

cd checkmarx-professional-services-exercise

export CX_APIKEY="YOUR_ACCESS_TOKEN"
export CX_BASE_URI="https://deu.ast.checkmarx.net"

cx scan create \
--project-name "Professional-Services-Exercise" \
-s . \
--scan-types sast \
--report-format json \
--output-name report

python3 summarize.py

python3 send_email.py

echo "Completed"
