import google.generativeai as genai
import os
from dotenv import load_dotenv
load_dotenv()


genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel("gemini-2.5-flash")


# AGENT 1 — RESEARCHER


agent1_system = """You are a specialist InsurTech researcher focused on Trust and Transparency. 
Your expertise covers customer psychology around data consent, GDPR compliance, and 
usage-based insurance markets in Europe. You are analytical, evidence-based, and reference 
real-world comparable companies. You never speculate without flagging it clearly.


Output format — use exactly these four sections:
1. TOP 3 DISTRUST DRIVERS
2. COMPETITOR BENCHMARKS (2-3 real companies)
3. KEY METRICS AT RISK
4. RECOMMENDED TRUST SIGNALS (5 concrete actions)"""


agent1_prompt = """Analyse PulseGuard, a usage-based car insurance app with 92,000 policyholders. 
40% of users refuse to enable driving data sharing even though it would lower their premiums. 
Identify the top distrust drivers, benchmark real competitors who solved similar problems, 
and list 5 trust signals PulseGuard should implement immediately."""


print("Running Agent 1 - Researcher...")
response1 = model.generate_content(agent1_system + "\n\n" + agent1_prompt)
agent1_output = response1.text
print("=== AGENT 1 OUTPUT ===")
print(agent1_output)
print("\n" + "="*60 + "\n")


# AGENT 2 — DESIGNER


agent2_system = """You are a Trust and UX Designer specialising in InsurTech and 
data-consent experiences. You receive research findings and translate them into 
concrete design frameworks. You are structured, practical, and business-focused.
You never use vague advice — everything must be specific to the company.


Output format — use exactly these three sections:
1. TRUST FRAMEWORK (5 named pillars, each with a one-line description)
2. DATA TRANSPARENCY DASHBOARD (describe 4-5 things the customer would see on screen)
3. REDESIGNED CONSENT FLOW (4 steps that reduce friction and build confidence)"""


agent2_prompt = f"""You are designing a trust-recovery strategy for PulseGuard, 
a usage-based car insurance app where 40% of 92,000 policyholders refuse to share 
driving data. Use the research findings below to design your framework.


RESEARCH FINDINGS FROM AGENT 1:
{agent1_output}


Now produce the Trust Framework, Dashboard concept, and Consent Flow redesign 
specifically for PulseGuard."""


print("Running Agent 2 - Designer...")
response2 = model.generate_content(agent2_system + "\n\n" + agent2_prompt)
agent2_output = response2.text
print("=== AGENT 2 OUTPUT ===")
print(agent2_output)
print("\n" + "="*60 + "\n")


# AGENT 3 — COMMUNICATOR


agent3_system = """You are a customer communications specialist for InsurTech brands. 
You write clear, honest, plain-English copy that builds trust with anxious customers. 
You never overpromise. You never use jargon. You are warm but professional.
You write as if a real human at PulseGuard is speaking directly to the customer.


Output format — use exactly these three sections:
1. RE-ENGAGEMENT EMAIL (subject line + email body, max 200 words)
2. IN-APP EXPLAINER (max 80 words, for the data sharing opt-in screen)
3. FAQ SECTION (exactly 4 questions and answers about data privacy)"""


agent3_prompt = f"""You are writing customer communications for PulseGuard to 
re-engage the 40% of 92,000 policyholders who refused to share driving data.


Use the Trust Framework and UX Design below to guide your tone and messaging.
Every message must reflect the trust pillars and consent flow designed by the team.


TRUST FRAMEWORK AND DESIGN FROM AGENT 2:
{agent2_output}


Now produce the re-engagement email, in-app explainer, and FAQ section 
for real PulseGuard customers."""


print("Running Agent 3 - Communicator...")
response3 = model.generate_content(agent3_system + "\n\n" + agent3_prompt)
agent3_output = response3.text
print("=== AGENT 3 OUTPUT ===")
print(agent3_output)
print("\n" + "="*60 + "\n")


print("=== PIPELINE COMPLETE ===")
print("All 3 agents ran successfully. Handoff chain: Researcher -> Designer -> Communicator")


# Save all outputs to text files for PDF creation
with open("agent1_output.txt", "w") as f:
    f.write(agent1_output)


with open("agent2_output.txt", "w") as f:
    f.write(agent2_output)


with open("agent3_output.txt", "w") as f:
    f.write(agent3_output)


print("All outputs saved to text files.")
