---
status: pending
tags: []
subject: Biochemistry
topic: Aromatic And Heterocyclic Amino Acid Metabolism
up: 522
---
# Serotonin

### SEROTONIN (5-HYDROXYTRYPTAMINE / 5-HT)

Serotonin is a biologically active amine and a vital [[Neurotransmitter Exocytosis|neurotransmitter]] derived from the essential aromatic amino acid [[Tryptophan]]. It plays a critical role in the regulation of the [[central nervous system]], vascular tone, and gastrointestinal motility.

#### Distribution in the Body
*   **[[Intestinal Mucosa]]:** The largest amount of Serotonin is synthesized and found here, specifically within the argentaffin cells.
*   **Central Nervous System (CNS):** Functions as a major neurotransmitter in the brain.
*   **[[Platelets]]:** Highly concentrated in platelets, which do not synthesize it but extract and store it from the blood to aid in vasoconstriction during bleeding.
*   **Mast Cells:** Stores small amounts of Serotonin.

---

### Biosynthesis of Serotonin
Normally, about 1% of dietary Tryptophan is channeled into the Serotonin synthesis pathway.

> [!warning] Diagram Alert
> Flowchart detailing the biosynthesis and degradation of Serotonin from Tryptophan, including enzymes and coenzymes

**Step 1: Hydroxylation (Rate-Limiting Step)**
*   **Reaction:** Tryptophan $\rightarrow$ 5-Hydroxytryptophan
*   **Enzyme:** Tryptophan hydroxylase
*   **Coenzyme/Cofactor:** Tetrahydrobiopterin ($BH_4$) and Molecular Oxygen ($O_2$).
*   *Note:* The coenzyme Tetrahydrobiopterin is oxidized to Dihydrobiopterin during this reaction.

**Step 2: Decarboxylation**
*   **Reaction:** 5-Hydroxytryptophan $\rightarrow$ Serotonin (5-Hydroxytryptamine) + $CO_2$
*   **Enzyme:** Aromatic amino acid decarboxylase (or 5-Hydroxytryptophan decarboxylase)
*   **Coenzyme:** Pyridoxal phosphate (PLP / Vitamin $B_6$)

---

### Degradation of Serotonin
The half-life of Serotonin is very short. It is rapidly inactivated to prevent continuous stimulation.

*   **Enzyme:** Monoamine oxidase (MAO)
*   **End Product:** [[5-Hydroxyindoleacetic acid]] (5-HIAA)
*   **Excretion:** 5-HIAA is excreted in the urine. 
*   **Normal Values:** Normal urinary excretion of 5-HIAA is **< 5 mg/day**.

---

### Functions of Serotonin

**Mnemonic for Serotonin Functions: "SMART"**
*   **S**leep and circadian rhythm regulation (Acts as the direct precursor for [[Melatonin]])
*   **M**ood, memory, and mentation (Elevates mood; causes a feeling of well-being)
*   **A**ppetite and temperature regulation
*   **R**eceptor-mediated vasoconstriction (Stimulates smooth muscle contraction in arterioles and bronchioles)
*   **T**ract motility (Increases gastrointestinal motility / peristalsis)

*Additional Role:* It acts as a potent vasoconstrictor to reduce blood loss at sites of tissue injury and reduces the sensitivity to pain.

---

### Clinical Correlations

#### 1. Carcinoid Syndrome (Argentaffinoma)
A malignant tumor of the argentaffin cells in the gastrointestinal tract leads to a massive overproduction of Serotonin.

*   **Pathophysiology:** Up to 60% of the body's Tryptophan pool is diverted to synthesize Serotonin (compared to the normal 1%). 
*   **The Pellagra Connection:** Because Tryptophan is massively shunted toward Serotonin, there is a severe decrease in the synthesis of [[Vitamin B3|Niacin]] (Vitamin $B_3$). This manifests as [[Vitamin B3\|Pellagra]]-like symptoms (Dermatitis, Diarrhea, Dementia).
*   **Clinical Features:**
    *   Intermittent diarrhea
    *   Cutaneous flushing and sweating
    *   Fluctuating [[Systemic hypertension|hypertension]]
    *   Bronchospasm and respiratory distress
    *   Right-sided heart failure (Serotonin is destroyed by MAO in the lungs, sparing the left heart).
*   **Laboratory Diagnosis:** Diagnosed by measuring the 24-hour urinary excretion of 5-HIAA. Excretion levels exceeding **25 mg/day** (often up to 400-500 mg/day in severe cases) strongly indicate [[Stomach - Carcinoid Syndrome|Carcinoid syndrome]].

| Feature | Normal Physiology | Carcinoid Syndrome |
| :--- | :--- | :--- |
| **Tryptophan utilized for Serotonin** | ~ 1% | Up to 60% |
| **Niacin Synthesis** | Normal | Severely Decreased $\rightarrow$ Pellagra |
| **Urinary 5-HIAA level** | < 5 mg/day | > 25 mg/day (Can reach >400 mg/day) |

#### 2. Psychiatric Disorders and Pharmacology
*   **Depression:** Low levels of Serotonin in the brain are heavily implicated in depressive psychosis.
*   **[[Selective Serotonin Reuptake Inhibitors]] (SSRIs):** Drugs used as antidepressants that inhibit the reuptake of Serotonin at the synaptic cleft, prolonging its mood-elevating action.
*   **Monoamine Oxidase Inhibitors (MAOIs):** Drugs (like iproniazid) that block the degradation of Serotonin by inhibiting Monoamine oxidase, thereby elevating brain serotonin levels and providing psychic stimulation.

#### 3. Hartnup Disease
An autosomal recessive defect in the absorption of Tryptophan (and other neutral amino acids) from the intestine and renal tubules. 
*   **Consequence:** Decreased availability of Tryptophan leads to decreased Serotonin and Niacin synthesis, resulting in neurological symptoms (ataxia) and Pellagra-like cutaneous photosensitivity.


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
