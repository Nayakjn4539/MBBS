---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 485
---

# Imipramine

### Drug Class & Overview
*   **Imipramine** belongs to the class of **Antidepressant Drugs (TCAs)**.
*   It is one of the prototypical and most commonly prescribed TCAs used primarily in psychiatric and neurological conditions.

### Mechanism of Action
*   **Primary Action:** It acts by competitively inhibiting the neuronal reuptake of biogenic amines, specifically **[[norepinephrine]] (NE)** and **[[serotonin]] (5-HT)**, into the presynaptic neuron.
*   By blocking the norepinephrine transporter and serotonin transporter, it permits these neurotransmitters to escape degradation and accumulate within the [[synaptic cleft]], thereby prolonging and enhancing their action on postsynaptic receptors.

> [!warning] Diagram Alert
> Flowchart illustrating the synaptic cleft showing imipramine blocking the reuptake transporters for norepinephrine and serotonin at the presynaptic terminal, leading to increased neurotransmitter concentration

### Pharmacokinetics
*   **Absorption & Distribution:** It is well absorbed through the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], highly bound to [[plasma proteins]], and widely distributed into tissues, including the [[central nervous system]] (CNS).
*   **Metabolism:** Metabolized in the liver by microsomal enzymes. A crucial pharmacokinetic feature is that it produces **active metabolites** (such as [[desipramine]]), which are responsible for the prolonged duration of action of the drug.
*   **Excretion:** It is primarily excreted in the urine as inactive metabolites.

### Therapeutic Uses (Indications)
*   **Major depression:** Highly effective in treating severe and endogenous forms of depression.
*   **[[Anaesthesia and Pain Relief#Chronic Pain|Chronic pain]]:** Widely utilized to provide considerable relief in neuropathic and chronic pain conditions, with or without comorbid depression.
*   **Attention deficit-hyperactivity disorder (ADHD):** Used as a first-line TCA for ADHD in children because it possesses fewer depressant properties compared to other medications, serving as a viable alternative to amphetamine-like drugs with fewer behavioral side effects.
*   **Nocturnal enuresis (Bedwetting):** Specifically indicated for primary nocturnal enuresis in children and adults.

### Dosage
*   **Typical Daily Dose:** 25-150 mg.
*   **Maximum Dose:** 300 mg daily.

### Adverse Effects
The side effect profile of imipramine is largely dictated by its blockade of various other neurotransmitter receptors.

| Receptor Blocked / Pathway | Associated Adverse Effects |
| :--- | :--- |
| **[[Muscarinic receptors]] (Anticholinergic)** | Dry mouth, blurred vision, [[constipation]], [[urinary retention]], and loss of visual accommodation. |
| **Alpha-1 adrenergic receptors** | Orthostatic hypotension (postural hypotension) and reflex [[tachycardia]]. |
| **Histamine H1 receptors** | [[Sedation]], drowsiness, and significant weight gain. |
| **Non-specific / CNS Toxicity** | Dose-dependent increase in [[seizures]], tremors, and severe [[cardiac arrhythmias]]. |

*Mnemonic to remember TCA Side Effects:*
**"TCAS"**
*   **T**achycardia & Tremors
*   **C**onstipation, Confusion & **C**ardiac arrhythmias
*   **A**nticholinergic effects & **A**lpha-1 blockade (leading to orthostatic hypotension)
*   **S**edation, **S**eizures & Sweating

### Overdose and Toxicity
*   TCA toxicity is extremely dangerous and can present with severe anticholinergic delirium, seizures, and life-threatening [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]].
*   **Treatment of Toxicity:** The first-line emergency treatment for cardiac arrhythmias induced by imipramine overdose is the intravenous administration of **[[sodium bicarbonate]] (NaHCO3)**.

### Contraindications & Drug Interactions
*   **Contraindications:** Due to its prominent anticholinergic side effects, imipramine is strongly contraindicated in patients with **[[benign prostatic hyperplasia]] (BPH)** and **[[glaucoma]]**.
*   **Drug Interactions:** Co-administration with **monoamine oxidase inhibitors (MAOIs)** is absolutely contraindicated due to the high risk of triggering a fatal **serotonin syndrome**. A strict washout period of at least 2 weeks is required before switching between a TCA and an MAOI.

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
