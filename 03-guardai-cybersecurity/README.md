# 🛡️ GuardAI — Cybersecurity & AppSec AI Agent

Practical project developed for the **Santander Bootcamp - Cybersecurity from Zero to Practice** ([DIO](https://dio.me)), built on top of the **Hermes Agent** framework and the base architecture from **DIO Agent**.

## 🎯 Objective
Specialize an AI agent to act as a consultative and strictly defensive Information Security / AppSec specialist. Instead of providing immediate commands or generic answers, **GuardAI** investigates the environment context, queries a structured security knowledge base, evaluates **Probability, Impact, and Severity** based on the **CIA Triad**, and provides prioritized mitigation plans.

---

## 🏗️ Architecture & Key Implementations

- **`agent/knowledge/security-basics.md`**: Foundational cybersecurity knowledge base covering Vulnerabilities, Threats, Risk, the **CIA Triad** (Confidentiality, Integrity, and Availability), and defensive best practices.
- **`skills/vulnerability-analysis/SKILL.md`**: Operational playbook that enforces context gathering (3 to 5 targeted questions) before suggesting any technical action, maintaining a 100% defensive posture.
- **`skills/vulnerability-analysis/README.md`**: Human-readable documentation explaining the purpose, triggers, and execution workflow of the skill.
- **`agent/persona.md` & `AGENTS.md`**: Updated the agent persona with the GuardAI specialization and registered the `vulnerability-analysis` skill in the routing table.
- **`app.py`**: Hands-on lab file used to validate **SQL Injection** detection, **MITRE ATT&CK** technique mapping, and remediation via parameterized queries.

---

## 🧪 Practical Evidence & Testing

### 1. AppSec Analysis & SQL Injection Mitigation (`app.py`)
The agent identified unsafe string concatenation in the SQL query, mapped the corresponding technique in the **MITRE ATT&CK** framework, and validated the fix after refactoring to parameterized queries (`?`).

![SQL Injection Analysis and Mitigation](assets/01-sqli-scan-mitigation.png)

### 2. Initial Consultative Triage (`vulnerability-analysis` Skill)
When presented with a generic scenario (*"I have a lab Ubuntu server exposed to the internet"*), the agent held back immediate commands and initiated essential context-gathering and evidence-preservation questions.

![GuardAI Initial Context Triage](assets/02-guardai-context-triage.png)

### 3. Context Deepening & Operational Safety
Following the initial response, the agent deepened the investigation—verifying alternative hypervisor/cloud console access to prevent administrative lockout before recommending firewall or SSH configuration changes.

![GuardAI Context Deepening](assets/03-guardai-deepening-context.png)

### 4. Risk Classification & Mitigation Plan
Once the full environment context was confirmed, the agent delivered a structured security assessment detailing the affected **CIA Triad** pillars, a **Risk Matrix** (Probability, Impact, and Severity), and prioritized hardening steps.

![Risk Matrix and Mitigation Plan](assets/04-guardai-risk-matrix.png)

---

## 🚀 How to Run Locally

1. Install **Hermes Agent** following the official documentation.
2. Open your terminal directly inside this project directory (`03-guardai-cybersecurity/`).
3. Start the interactive agent:
   ```bash
   hermes
   ```
4. Test the defensive workflow with a security scenario (e.g., *"I have an Ubuntu server exposed to the internet, what should I do?"*).
