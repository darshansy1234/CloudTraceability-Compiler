\# CloudTraceability Compiler (CTC)



\*\*Cost-Aware AWS Cloud Forensic Readiness and Automated Evidence Optimization Platform\*\*



\## Overview



CloudTraceability Compiler (CTC) is a Python-based prototype designed to analyze AWS incident evidence, identify missing evidence fields, simulate evidence gaps, and recommend evidence-source combinations using illustrative cost units.



It also collects real AWS CloudTrail management events through Boto3 and generates JSON and CSV reports.



\## Key Features



\- AWS CloudTrail management event collection using Boto3.

\- Weighted evidence sufficiency analysis.

\- Three incident scenarios: S3 bucket policy changes, EC2 instance state changes, and IAM policy changes.

\- Evidence gap simulation.

\- Evidence source optimization using illustrative relative cost units.

\- Automated JSON and CSV report generation.

\- Automated testing with pytest.



\## Architecture



```text

CloudTraceability-Compiler/

│

├── evidence\_collector/

│   └── cloudtrail\_collector.py

├── evidence\_engine/

│   ├── evidence\_analyzer.py

│   └── scenario\_registry.py

├── optimization\_engine/

│   ├── evidence\_optimizer.py

│   └── source\_catalog.py

├── simulator/

│   └── gap\_simulator.py

├── datasets/

│   └── sample\_incident.json

├── reports/

│   ├── report\_generator.py

│   └── test\_\*.py

├── main.py

├── README.md

└── .gitignore

```



\## Technology Stack



\- Python

\- AWS CloudTrail

\- AWS IAM

\- Boto3

\- JSON and CSV

\- pytest

\- AWS CLI



\## Setup



\### 1. Clone the repository



```bash

git clone YOUR\_GITHUB\_REPOSITORY\_URL

cd CloudTraceability-Compiler

```



\### 2. Create a virtual environment



```bash

python -m venv venv

```



Activate it on Windows:



```powershell

venv\\Scripts\\Activate.ps1

```



\### 3. Install dependencies



```bash

pip install boto3 pytest

```



\### 4. Configure AWS credentials



Configure a dedicated read-only AWS CLI profile:



```bash

aws configure --profile ctc-readonly

```



Set the region to `ap-south-1`.



Never commit AWS access keys or secret credentials to this repository.



\### 5. Run the project



```bash

python main.py

```



\### 6. Run tests



```bash

python -m pytest reports -v

```



\## Security



\- Uses a dedicated IAM identity for CloudTrail event lookup.

\- Requires only the permissions needed for the current collector.

\- Does not embed AWS credentials in source code.

\- Generated reports and local environment files are excluded through `.gitignore`.



\## Current Limitations



\- Live integration currently collects selected S3 bucket policy management events from CloudTrail Event History.

\- CloudTrail Event History provides a limited management-event view, not a complete forensic archive.

\- AWS Config and CloudWatch source mappings are currently modeled, not live integrations.

\- Evidence sufficiency measures configured field presence; it does not verify evidence authenticity or forensic completeness.

\- Optimization costs are illustrative relative units, not actual AWS prices.

\- This is an educational portfolio prototype, not a production forensic platform.



\## Future Improvements



\- AWS Config integration.

\- CloudWatch evidence integration.

\- Persistent CloudTrail trail and S3 log archive integration.

\- Additional incident scenarios.

\- Evidence provenance and integrity validation.

\- Improved optimization algorithms.



\## Author



\*\*Darshan S Y\*\*



2026 B.E. Graduate – Computer Science and Engineering (Data Science)



GitHub: https://github.com/darshansy1234

