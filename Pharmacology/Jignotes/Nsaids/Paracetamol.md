---
status: pending
tags: []
subject: Pharmacology
topic: Nsaids
up: 178
---


# Paracetamol ([[Acetaminophen]])

Paracetamol, also widely known as acetaminophen or chemically as N-acetyl-p-aminophenol, is the active metabolite of phenacetin. Although frequently grouped with NSAIDs (NSAIDs), it is fundamentally a non-narcotic analgesic and antipyretic agent that possesses very weak anti-inflammatory activity. 

### Mechanism of Action
*   **Central COX Inhibition:** Reduces body temperature and raises the pain threshold primarily by inhibiting the enzyme cyclooxygenase (COX) within the [[central nervous system]].
*   **Peroxide Sensitivity:** Its ability to inhibit cyclooxygenase is notably poor in the presence of peroxides, which are highly concentrated at peripheral sites of inflammation. This environmental sensitivity explains its lack of significant peripheral anti-inflammatory effects.
*   **TRPA1 Activation:** Its antinociceptive and antipyretic effects may also be mediated by a metabolite (N-acetyl-p-benzoquinone imine) that activates the TRPA1 receptor, thereby reducing voltage-gated calcium and sodium currents in primary sensory neurons.
*   **COX-3 Variant:** Some evidence suggests it may specifically inhibit COX-3, a splice variant of COX-1 found in the brain, though its exact role in humans remains under investigation.

### Pharmacological Actions
*   **Central Nervous System (CNS):** Excellent analgesic and antipyretic efficacy.
*   **Cardiovascular and Respiratory Systems:** Unlike [[aspirin]], it does not stimulate respiration and has no significant actions on the [[Omega-3 Fatty Acid#Cardiovascular System|cardiovascular system]] or acid-base balance.
*   **Gastrointestinal and Hematological Systems:** Causes only mild gastric irritation and does not affect platelet function or prolong bleeding time.
*   **Renal System:** It does not act as a uricosuric agent.

### Pharmacokinetics
*   **Absorption:** Rapidly and well-absorbed after oral administration.
*   **Distribution:** Approximately 30% bound to [[plasma proteins]].
*   **Metabolism:** Extensively metabolized by hepatic microsomal enzymes primarily via glucuronide conjugation (60%) and sulfate conjugation (20%). 
*   **Excretion:** Eliminated through the kidneys as inactive conjugates.

> [!warning] Diagram Alert
> flowchart showing the normal metabolism of paracetamol via glucuronidation and sulfation versus the toxic pathway via CYP2E1 forming the toxic metabolite NAPQI and subsequent glutathione depletion

### Therapeutic Uses and Dosage
Paracetamol is the first-choice analgesic and antipyretic for mild-to-moderate pain, particularly when aspirin is contraindicated (e.g., in patients with aspirin hypersensitivity, bleeding disorders, or a history of [[peptic ulcer disease]]). It is safe for use across all age groups, including infants, the elderly, and pregnant or lactating women.

*   **Adult Dosage:** The conventional oral dose is 325 to 650 mg every 4 to 6 hours. 
*   **Pediatric Dosage:** 10 to 15 mg/kg per dose. A maximum of five doses should be administered in a 24-hour period.
*   **Maximum Daily Limit:** Total daily doses should not exceed 4 g in healthy adults. For individuals with a history of heavy alcohol use, the limit is restricted to 2 g/day.

### Adverse Effects
At therapeutic doses, paracetamol is exceptionally well tolerated. Mild hypersensitivity reactions, such as skin rashes, are rare.

*Mnemonic for Paracetamol Advantages:* **SAFE**
*   **S**afe in pregnancy and lactation.
*   **A**sthma patients can use it safely (unlike aspirin which can trigger bronchospasm).
*   **F**ever reduction is excellent (potent antipyretic).
*   **E**nteric mucosa is spared (negligible gastric irritation).

### Toxicity and Overdose (Acetaminophen Poisoning)
Overdose of paracetamol (typically >10 g total or 150-450 mg/kg) represents a medical emergency due to severe [[Alcohol Toxicity|hepatotoxicity]].

**Pathophysiology of Toxicity:**
1.  **Pathway Saturation:** In overdose, the normal glucuronidation and sulfation pathways become saturated.
2.  **Toxic Metabolite Formation:** The excess drug is shunted to the cytochrome P450 system (specifically CYP2E1), leading to the overproduction of a highly reactive, hepatotoxic metabolite known as N-acetyl-p-benzoquinone imine (NAPQI).
3.  **Glutathione Depletion:** Normally, hepatic [[glutathione]] detoxifies NAPQI. In overdose, glutathione stores are rapidly depleted.
4.  **Cell Death:** The unbound NAPQI interacts with nucleophilic cellular macromolecules, culminating in hepatocyte death and hepatic necrosis (characteristically centrilobular necrosis with periportal sparing).
*Note:* Chronic alcohol use induces CYP2E1 and depletes glutathione, significantly enhancing the risk of hepatotoxicity even at lower doses.

> [!warning] Diagram Alert
> graph of the Rumack-Matthew nomogram plotting serum acetaminophen concentration against time elapsed since ingestion to determine toxicity risk

**Management of Overdose:**
*   **Risk Assessment:** The Rumack-Matthew nomogram is utilized following an acute ingestion to determine the necessity of antidote therapy based on the time of ingestion and the serum acetaminophen level (most useful between 4 and 24 hours post-ingestion).
*   **Antidote Therapy:** N-acetylcysteine (NAC) is the definitive antidote. It functions as a sulfhydryl donor, a glutathione precursor, and a glutathione substitute, directly aiding in the detoxification of NAPQI.
*   **Timing:** N-acetylcysteine is most effective when initiated within 8 to 10 hours of ingestion.
*   **Advanced Care:** If the patient progresses to fulminant liver failure and does not respond to medical management, an emergency liver transplantation may be indicated.

### Comparative Summary: Paracetamol vs. Aspirin

| Feature | Paracetamol | Aspirin |
| :--- | :--- | :--- |
| **Anti-inflammatory efficacy** | Weak / Negligible | Strong |
| **Gastric irritation** | Mild (safe in peptic ulcer disease) | High (ulcerogenic) |
| **Effect on platelets** | No effect | Irreversibly inhibits cyclooxygenase |
| **Uricosuric effect** | No | Yes (at high doses) |
| **Use in pediatric viral fever** | Safe | Contraindicated (risk of Reye's syndrome) |
| **Primary Toxicity** | Hepatic necrosis | Salicylism, Acid-base disturbances |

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
