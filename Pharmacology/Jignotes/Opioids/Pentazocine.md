---
status: pending
tags: []
subject: Pharmacology
topic: Opioids
up: 545
---

# Pentazocine

Pentazocine is a synthetically prepared opioid analgesic designed to provide effective [[analgesia]] while exhibiting a lower abuse potential compared to pure mu-opioid receptor agonists like [[Morphine]]. It belongs to the class of **mixed agonist-antagonist opioids**. 

#### Classification and Mechanism of Action
Pentazocine exerts a complex mechanism of action on different [[opioid receptors]] in the [[central nervous system]] and spinal cord:
*   **Kappa (κ) opioid receptor Agonist:** It acts primarily as an agonist at the κ-receptors, which is responsible for mediating its analgesia (primarily spinal) and its sedative effects.
*   **Mu (µ) opioid receptor Antagonist/Weak Partial Agonist:** It has weak antagonistic or partial agonistic activity at µ-receptors. 

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of pentazocine at kappa and mu receptors and its downstream physiological effects

#### Pharmacological Actions
*   **Central Nervous System:** 
    *   **Analgesia:** Produces effective pain relief, but it has a **lower ceiling effect** compared to Morphine. An oral dose of about 50 mg is equivalent to 60 mg of oral [[Codeine]]. 
    *   **Respiratory Depression:** Induces dose-dependent respiratory depression, but features a definitive **ceiling effect**; doses beyond 50–100 mg do not produce further respiratory depression.
    *   **Subjective Effects:** At lower doses, it produces pleasurable, opiate-like effects. However, at higher doses (>60–90 mg), it prominently elicits unpleasant **psychotomimetic effects** (mediated by κ and σ receptors), including dysphoria, hallucinations, racing thoughts, and distorted body image.
*   **[[Omega-3 Fatty Acid#Cardiovascular System|Cardiovascular System]]:** 
    *   Unlike typical µ-agonists, high doses of Pentazocine cause **sympathetic stimulation**, resulting in [[tachycardia]] and elevated [[blood pressure]]. 
    *   This leads to an increase in cardiac work and myocardial oxygen demand.
*   **[[Right-Sided Heart Failure#Gastrointestinal Tract|Gastrointestinal Tract]]:**
    *   Causes less biliary spasm and [[constipation]] than Morphine.
    *   [[Vomiting]] is also less frequent.

#### Clinical Uses
*   **Moderate to Severe Pain:** Used for the relief of pain, particularly where pure µ-agonists are not desired. 
*   **Preoperative Medication:** Used as a supplement to general anesthesia.

#### Adverse Effects
*   **Psychotomimetic effects:** Dysphoria, nightmares, and hallucinations.
*   **[[Effects of Alcohol#Cardiovascular Effects|Cardiovascular effects]]:** [[Cardiovascular Diseases|Hypertension]] and tachycardia.
*   **General:** [[Sedation]], [[Sweating Mechanism|sweating]], dizziness, and lightheadedness.

#### Important Precautions and Contraindications
*   **Myocardial Infarction / Coronary Ischemia:** Highly contraindicated in acute myocardial infarction because its sympathetic stimulation raises cardiac work and worsens cardiac ischemia.
*   **Opioid Dependence:** Because of its µ-receptor antagonist properties, administering Pentazocine to a patient physically dependent on pure µ-agonists (like Morphine or [[Heroin]]) can readily precipitate a severe **withdrawal syndrome**.
*   **Abuse Deterrent Formulation:** To combat illicit intravenous abuse, oral Pentazocine tablets are manufactured as a fixed-dose combination with [[Naloxone]]. If taken orally as prescribed, the Naloxone undergoes extensive first-pass metabolism and has no effect. If crushed and injected intravenously, the Naloxone actively blocks the opioid receptors, preventing the "high" and causing instant withdrawal.

#### Comparative Table: Pentazocine vs. Morphine

| Feature | Pentazocine | Morphine |
| :--- | :--- | :--- |
| **Receptor Profile** | κ-agonist, µ-antagonist/partial agonist | Pure µ-agonist |
| **Analgesia** | Lower ceiling effect | High ceiling effect |
| **Respiratory Depression** | Demonstrates a ceiling effect | Dose-dependent, potentially fatal |
| **Cardiovascular System** | ↑ Heart rate, ↑ Blood pressure | ↓ Blood pressure (vasodilation) |
| **Use in Myocardial Infarction** | Contraindicated | Drug of choice for ischemic pain |
| **Psychotomimetic Effects**| High incidence (dysphoria) | Very rare (typically euphoria) |

#### Mnemonic for Pentazocine
To remember the high-yield facts, remember the word **PENTA**:
*   **P**artial agonist at µ / Pure agonist at κ 
*   **E**levates blood pressure and heart rate
*   **N**aloxone added to oral pills (prevents IV abuse)
*   **T**hought disturbances (Dysphoria/Hallucinations at high doses)
*   **A**nalgesia with a ceiling effect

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
