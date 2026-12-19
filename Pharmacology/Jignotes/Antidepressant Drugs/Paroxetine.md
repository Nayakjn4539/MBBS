---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 498
---

# Paroxetine

**Paroxetine** is a widely prescribed antidepressant medication belonging to the class of [[Selective Serotonin Reuptake Inhibitors]] (SSRIs). It is heavily utilized for both mood and anxiety-related psychiatric conditions.

> [!warning] Diagram Alert
> Illustration of a serotonergic synapse demonstrating Paroxetine blocking the Serotonin Transporter (SERT) on the presynaptic membrane, leading to accumulation of serotonin in the synaptic cleft

#### Mechanism of Action
*   **Target:** Highly selective for the serotonin transporter (SERT).
*   **Action:** Binds to and inhibits SERT on the presynaptic neuron, preventing the reuptake of [[serotonin]] (5-HT).
*   **Result:** Increases the concentration and dwell time of serotonin within the [[synaptic cleft]], enhancing serotonergic neurotransmission.
*   **Selectivity:** Exhibits very little effect on the norepinephrine transporter (NET).

#### Therapeutic Uses
Paroxetine is indicated for a variety of psychiatric disorders, including:
*   Depression
*   Anxiety disorders
*   Obsessive-compulsive disorder (OCD)
*   Post-traumatic stress disorder (PTSD)

#### Pharmacokinetics & Metabolism
*   **Metabolism:** Paroxetine is extensively metabolized in the liver primarily by the [[cytochrome P450]] system, notably the CYP2D6 isoenzyme.
*   **Pharmacogenomics:** Genetic polymorphisms in CYP2D6 can lead to patients being ultra-rapid or poor metabolizers, requiring specific dosing recommendations to avoid drug toxicity or therapeutic failure.
*   **Inhibition:** Paroxetine acts as an inhibitor of CYP2D6, leading to numerous potential drug-drug interactions.

#### Adverse Effects
Adverse drug reactions for Paroxetine can be broken down by system:

| System | Common Side Effects |
| :--- | :--- |
| **Central Nervous System** | Drowsiness and [[sedation]] (tolerance usually develops after a few days), insomnia, vivid dreams, and transient anxiety. |
| **Gastrointestinal** | Nausea, vomiting, loose stools, and general GI disturbances. |
| **Sexual** | High incidence of sexual dysfunction, including delayed ejaculation, anorgasmia, and [[erectile dysfunction]]. |
| **Metabolic & Hematologic** | Weight gain and an increased risk of bleeding. |

*   **Severe Warnings:**
    *   May precipitate mania or hypomania in susceptible individuals.
    *   Risk of precipitating [[seizures]].
    *   May increase the risk of suicidal thoughts and behavior.

#### Drug Interactions & Contraindications
*   **Monoamine Oxidase Inhibitors (MAOIs):** Co-administration of Paroxetine with MAOIs is strictly contraindicated due to the high risk of precipitating a potentially fatal Serotonin syndrome.
*   **CYP Interactions:** Because Paroxetine is metabolized by and inhibits CYP enzymes, it can elevate plasma concentrations of other drugs sharing this pathway, increasing the risk of drug toxicity.

#### ðŸ§  Mnemonic for SSRI Side Effects
Remember the **7 S's** of SSRIs like Paroxetine:
1. **S**tomach upset (Nausea, GI disturbances)
2. **S**exual dysfunction (Anorgasmia, delayed ejaculation)
3. **S**erotonin syndrome (when combined with MAOIs)
4. **S**leep disturbances (Insomnia or drowsiness/vivid dreams)
5. **S**uicidal ideation (Increased risk of suicidal thoughts)
6. **S**ize increase (Weight gain)
7. **S**eizures / **S**weating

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
