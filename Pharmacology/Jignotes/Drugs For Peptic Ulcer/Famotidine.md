---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Peptic Ulcer
up: 755
---

# Famotidine

Famotidine is a highly selective H2-histamine receptor blocker (H2-blocker) widely utilized in the management of acid-peptic disorders such as [[Peptic Ulcer Disease]] and [[Gastro-oesophageal reflux Disease|Gastroesophageal Reflux Disease]] (GERD). 

#### Mechanism of Action
*   **Receptor Antagonism:** Like other drugs in its class, famotidine blocks [[histamine]]-induced gastric acid secretion.
*   **Binding Characteristic:** While most H2-blockers are strictly competitive antagonists, the antagonism exhibited by famotidine is partly noncompetitive. This unique characteristic is due to its stronger binding affinity to the H2 receptors located on the [[parietal cells]].
*   **Secretory Inhibition:** It dose-dependently suppresses all phases of gastric secretion (basal, psychic, neurogenic, and gastric), with a particularly profound suppression of basal nocturnal acid secretion. 

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of Famotidine on the gastric parietal cell, showing the blockade of H2 receptors and subsequent inhibition of the cAMP-dependent pathway leading to decreased proton pump activity.

#### Pharmacokinetics
Famotidine distributes widely throughout the body following administration and is primarily eliminated via the [[kidney]]. It acts as a substrate for the organic anion transporters OAT1 and OAT3. 

| Pharmacokinetic Parameter | Value / Characteristics |
| :--- | :--- |
| **Oral Bioavailability** | 37% (Range: 20-66%) |
| **Plasma Protein Binding** | 20% |
| **Volume of Distribution** | 1.1-1.4 L/kg |
| **Clearance** | 4.3-6.9 mL/min/kg |
| **Half-Life ($t_{1/2}$)** | 2.5-4.0 hours |
| **Peak Time** | 2.3 hours (Range: 1-4 hours) |
| **Urinary Excretion** | 65-80% (primarily unchanged) |

*Note: The half-life of famotidine is increased in patients with renal dysfunction, requiring careful dosage adjustments. Dose reductions are also indicated for the elderly and neonates.*

#### Clinical Indications and Dosages
Famotidine is available in both oral and intravenous (IV) formulations. 

| Indication / Patient Group | Route | Recommended Dosage |
| :--- | :--- | :--- |
| **Gastroesophageal Reflux Disease (Adults)** | Oral | 10-20 mg twice daily for up to 12 weeks |
| **Gastroesophageal Reflux Disease (Infants < 3 months)**| Oral | 0.5 mg/kg/day at bedtime or divided every 12 hours |
| **Severe Acid-Peptic Disease / Hospitalized** | IV (Intermittent Bolus) | 20 mg every 12 hours |
| **Severe Acid-Peptic Disease / Hospitalized** | IV (Continuous Infusion)| 1.7 mg/hour |

#### Adverse Effects and Precautions
*   **General Tolerability:** Famotidine is generally very safe and well-tolerated. Overall incidence of side effects (such as headache, dizziness, and diarrhea or constipation) is low and often similar to placebo.
*   **Drug Interactions:** Compared to older H2-blockers like [[cimetidine]], famotidine has a much lower propensity for inhibiting hepatic metabolism via cytochrome P450 enzymes, making clinically relevant drug interactions rare.
*   **Renal Impairment:** Because the drug is cleared primarily by the kidneys, accumulation can occur in cases of impaired renal clearance. Dosages must be decreased in patients with renal disease.

#### Mnemonic for Famotidine Features
Remember the acronym **FAM**:
*   **F**irm binding: Exhibits partly noncompetitive antagonism due to stronger binding to the H2 receptors.
*   **A**cid suppression: Highly effective in treating Peptic Ulcer Disease and Gastroesophageal Reflux Disease.
*   **M**ainly renal excretion: Demands dosage adjustments in patients with renal dysfunction.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
