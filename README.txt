1. Install Python3
2. Install Checkmarx CLI
3. Configure CX_APIKEY
4. Run:
   chmod +x build.sh
   ./build.sh

The script:
- Pulls source code
- Initiates Checkmarx scan
- Generates JSON report
- Parses vulnerabilities
- Creates HTML summary
- Sends email notification
