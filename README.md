# PulseGuard — Multi-Agent AI Pipeline


### Project Overview
A three-agent AI pipeline built for PulseGuard, a usage-based car 
insurance InsurTech. The pipeline addresses a critical trust deficit 
where 40% of 92,000 policyholders refuse to share driving data.


### Business Scenario
- Company: PulseGuard (InsurTech)
- Analytical Lens: Trust & Transparency
- Core Problem: 40% data opt-out rate among 92,000 policyholders


### Agent Pipeline
| Agent | Archetype | Role |
|-------|-----------|------|
| TrustLens | Researcher | Analyses distrust drivers and benchmarks competitors |
| TrustArchitect | Designer | Designs trust framework and consent flow |
| TrustVoice | Communicator | Produces customer-facing communications |


### Setup Instructions
1. Clone this repository
2. Install dependencies: pip install google-generativeai python-dotenv
3. Create a .env file with your Gemini API key:
   GEMINI_API_KEY=your_key_here
4. Run: python pipeline.py


### Tech Stack
- Python 3
- Google Gemini API 
- python-dotenv for environment variables
