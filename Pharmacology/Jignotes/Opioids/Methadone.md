---
status: pending
tags: []
subject: Pharmacology
topic: Opioids
up: 537
---

# Methadone

**Methadone** is a synthetic, orally effective, long-acting opioid analgesic primarily utilized for the management of severe chronic pain and as a cornerstone in the treatment of opioid use disorder (both detoxification and maintenance therapy). 

#### 1. Mechanism of Action
Unlike traditional opioids that act selectively, methadone has a unique, triple mechanism of action, making it highly versatile:
1. **Mu-opioid receptor agonist:** Full agonist at the Î¼-opioid receptor, providing potent [[analgesia]] and preventing withdrawal symptoms.
2. **NMDA receptor antagonist:** Blocks the N-methyl-d-aspartate receptor, which helps mitigate opioid tolerance and is highly effective for neuropathic pain.
3. **Monoamine reuptake inhibitor:** Inhibits the presynaptic reuptake of both [[serotonin]] and [[norepinephrine]], further enhancing pain modulation in the descending inhibitory pathways.

#### 2. Pharmacokinetics
The pharmacokinetic profile of methadone is highly variable among individuals and differs significantly from its analgesic profile.

| Parameter | Clinical Characteristic |
| :--- | :--- |
| **Absorption** | Highly effective orally with excellent bioavailability (unlike [[morphine]]). |
| **Distribution** | Extremely lipophilic; rapidly distributed and slowly released from adipose tissue and other body compartments. |
| **Metabolism** | Metabolized extensively in the liver by multiple CYP450 isoenzymes (especially CYP3A4 and CYP2B6). Has *no active metabolites*. |
| **Excretion** | Excreted almost exclusively in the feces. Because it lacks active metabolites and relies on biliary excretion, it is a safe option in patients with renal dysfunction. |
| **Half-life (tÂ½)** | Long and variable: **12 to 40 hours** (can extend up to 150 hours). |
| **Analgesic Duration** | Much shorter than the half-life: **4 to 8 hours**. |
| **Steady State** | Attainment of steady state takes anywhere from 35 hours to 2 weeks. Dosage adjustments should only occur every 5 to 7 days. |

> [!warning] Diagram Alert
> Line graph demonstrating the discrepancy between the short duration of analgesia (4-8 hours) and the long elimination half-life (12-150 hours), highlighting the risk of toxic drug accumulation upon repeated dosing without proper titration

#### 3. Clinical Indications
*   **Opioid Dependence:** Used in certified clinics for methadone maintenance therapy and detoxification of individuals addicted to [[heroin]] or prescription opioids. It provides a milder, but more protracted (days to weeks), withdrawal syndrome compared to other opioids. It blocks the euphoric "high" of illicit opioids due to cross-tolerance.
*   **[[Anaesthesia and Pain Relief#Chronic Pain|Chronic Pain]]:** Especially effective in patients suffering from both nociceptive pain and neuropathic pain (e.g., diabetic neuropathy, cancer pain) due to its NMDA antagonism and monoamine reuptake inhibition.

#### 4. Adverse Effects and Toxicity
The adverse effect profile shares similarities with other Î¼-opioid agonists but possesses distinct life-threatening risks:
*   **Respiratory Depression:** Peak respiratory depression occurs *later* and persists *longer* than the peak analgesic effect. This creates a severe risk of lethal overdose if patients take additional doses when the pain relief wears off but the drug is still accumulating.
*   **Cardiotoxicity:** Can cause QTc prolongation, which may lead to life-threatening [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]] such as Torsades de pointes. 
*   **Gastrointestinal effects:** Causes [[constipation]] and nausea, though generally considered less constipating than morphine.
*   **CNS effects:** [[Sedation]], dysphoria, dizziness, and miosis (pinpoint pupils).
*   **Physical dependence:** Like all opioids, it causes dependence and tolerance.

#### 5. Drug Interactions
Because it is metabolized by multiple hepatic enzymes, methadone is highly susceptible to drug-drug interactions:
*   **CYP450 Inhibitors:** (e.g., macrolides, azole antifungals) can increase methadone levels, leading to respiratory depression and arrhythmias.
*   **CYP450 Inducers:** (e.g., [[rifampin]], [[phenytoin]], [[carbamazepine]]) can accelerate clearance and precipitate opioid withdrawal.
*   **Other CNS depressants:** Concurrent use with [[benzodiazepines]] or [[Alcohol - Acute and Chronic|ethanol]] drastically increases the risk of fatal respiratory failure.

#### 6. Methadone vs. Morphine
| Feature | Methadone | Morphine |
| :--- | :--- | :--- |
| **Oral Bioavailability** | Excellent | Poor (high first-pass metabolism) |
| **Receptors** | Mu receptor, NMDA receptor, Monoamine transporters | Primarily Mu receptor |
| **Neuropathic Pain** | Highly effective | Less effective |
| **Renal Failure** | Safe (fecal excretion, no active metabolites) | Unsafe (active metabolites accumulate) |
| **Euphoria** | Less intense | Highly intense |
| **Arrhythmia Risk** | High (QTc prolongation) | Low |

#### ðŸ§  Easy Memory Mnemonic
To remember the high-yield facts about Methadone, just remember **M.E.T.H.A.D.O.N.E.**!

*   **M** - **Mu agonist**
*   **E** - **Eliminated in feces** (Safe for [[Acute renal failure|renal failure]])
*   **T** - **Treats neuropathic pain** and opioid addiction
*   **H** - **Half-life is HUGE** (longer than analgesia)
*   **A** - **Arrhythmia risk** (QTc prolongation)
*   **D** - **Delayed respiratory depression**
*   **O** - **Orally effective** (high bioavailability)
*   **N** - **NMDA receptor antagonist**
*   **E** - **Exhibits reuptake inhibition** (Serotonin & Norepinephrine)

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
