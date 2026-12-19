---
status: pending
tags: []
subject: Pharmacology
topic: Opioids
up: 550
---
# Naltrexone

Naltrexone is a pure, competitive opioid antagonist that is chemically related to [[Naloxone]] but possesses distinct pharmacokinetic advantages, making it highly valuable in addiction medicine. 

#### Mechanism of Action
*   **Receptor Blockade:** Acts as a competitive antagonist primarily at mu-opioid receptors within the [[central nervous system]]. 
*   **Lack of Agonism:** It is completely devoid of subjective or agonistic effects.
*   **Reward Pathway Modulation:** By antagonizing [[opioid receptors]], it blunts endogenous opioid activity and decreases dopamine transmission in the mesolimbic reward pathways. This reduces the reinforcing, pleasurable effects of both alcohol and exogenous opioids.

#### Pharmacokinetics
*   **Route of Administration:** Available in both oral formulations and as an extended-release intramuscular injection.
*   **Absorption:** Exhibits high oral bioavailability, which is a major distinction from Naloxone (which undergoes extensive first-pass metabolism).
*   **Duration of Action:** Highly long-acting, with effects lasting 1–2 days after a single oral dose, allowing for convenient once-daily dosing.

#### Clinical Indications
**1. Opioid Use Disorder (OUD)**
*   Used for maintenance therapy, also known as **"opioid blockade therapy"** in post-addicts.
*   If a patient takes an opioid while on Naltrexone, the drug completely blocks the subjective effects (euphoria), thereby extinguishing the drug craving and preventing relapse.
*   **Crucial Prerequisite:** Patients must be completely detoxified and strictly opioid-free for **7 to 10 days** before initiating therapy to avoid precipitating a severe withdrawal syndrome.

**2. Alcohol Use Disorder (AUD)**
*   Considered a first-line pharmacotherapy for alcohol dependence.
*   Effectively reduces the craving for alcohol, decreases the number of drinking days, and prevents the relapse of heavy drinking.

#### Dosage & Administration
*   **Oral:** Typically 50 mg/day.
*   **Intramuscular (Depot):** 380 mg administered every 4 weeks (monthly). The injectable form significantly improves patient compliance and adherence.

#### Adverse Effects
*   **Hepatic:** Dose-dependent [[Alcohol Toxicity|hepatotoxicity]].
*   **Gastrointestinal:** Nausea is one of the most common early side effects.
*   **Neurological/Psychiatric:** Can cause headache, dysphoria, depression, and occasional anxiety.

#### Contraindications & Precautions
*   **Active Opioid Use:** Absolute contraindication in patients concurrently taking [[opioid analgesics]] or those physically dependent on opioids. 
*   **Liver Disease:** Contraindicated in patients with active [[Chronic Liver Disease|liver disease]], frank liver failure, or those with baseline aminotransferase (AST/ALT) levels greater than 3 times the upper limit of normal.

---

#### Comparison: Naltrexone vs. Naloxone

| Feature | Naltrexone | Naloxone |
| :--- | :--- | :--- |
| **Primary Indication** | Maintenance therapy for opioid dependence & alcohol dependence | Acute treatment of opioid overdose |
| **Administration Route** | Oral, Intramuscular depot | Intravenous, Intramuscular, Intranasal |
| **Duration of Action** | Long-acting (1–2 days) | Short-acting (1–2 hours) |
| **Bioavailability** | High oral bioavailability | Poor oral bioavailability |
| **Hepatotoxicity** | High risk at elevated doses | Minimal risk |

---

> [!warning] Diagram Alert
> Flowchart illustrating the mechanisms of action of naltrexone on the mesolimbic dopamine reward pathway vs. direct mu-opioid receptor blockade in the central nervous system.

#### 🧠 Mnemonic: NALTREXONE
*   **N** - **N**o opioids allowed (must be 7-10 days opioid-free)
*   **A** - **A**lcohol Use Disorder (first-line treatment)
*   **L** - **L**ong-acting (1-2 days orally, 4 weeks IM)
*   **T** - **T**oxic to liver (monitor AST/ALT)
*   **R** - **R**educes craving and relapse
*   **E** - **E**xtended-release depot formulation available


---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
