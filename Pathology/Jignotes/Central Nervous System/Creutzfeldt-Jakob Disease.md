---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1052
---

# Creutzfeldt-Jakob Disease

### Creutzfeldt-Jakob Disease (CJD)

Creutzfeldt-Jakob disease (CJD) is the most common type of spongiform encephalopathy affecting the central nervous system. It is a fatal, degenerative neurological disorder caused by the accumulation of an abnormal prion protein. A unique characteristic of prion proteins is that they are infectious proteinaceous particles entirely lacking [[Nucleic Acids|nucleic acid]] ([[DNA]] or RNA). 

#### Etiopathogenesis and Molecular Basis

The core pathogenesis of Creutzfeldt-Jakob disease revolves around the structural conformational change of a normal host protein. 

1. **Normal State:** The normal prion protein is physiologically expressed in central nervous system neurons in an $\alpha$-helical configuration, designated as $PrP^c$.
2. **Pathological Conversion:** Disease occurs when this normal protein undergoes a conformational change into a $\beta$-pleated sheet structure, designated as $PrP^{sc}$. 
3. **Vicious Cycle:** The newly formed pathologic $PrP^{sc}$ protein is highly resistant to degradation. Furthermore, it possesses the unique ability to induce the conversion of existing normal $PrP^c$ proteins into the pathologic $PrP^{sc}$ form, creating a self-propagating vicious cycle.
4. **Accumulation:** The non-degradable abnormal proteins accumulate and deposit as amyloid APr within the brain tissue, leading to cellular toxicity and cell death.

> [!warning] Diagram Alert
> flowchart showing the conversion of normal alpha helical prion protein prpc to abnormal beta pleated sheet prpsc and subsequent accumulation causing neuronal damage

| Feature | Normal Prion Protein ($PrP^c$) | Pathologic Prion Protein ($PrP^{sc}$) |
| :--- | :--- | :--- |
| **Secondary Structure** | $\alpha$-helical configuration | $\beta$-pleated sheet conformation |
| **Degradability** | Easily degradable | Not degradable (resistant to proteases) |
| **Pathogenicity** | Normal physiologic function | Aggregates, induces conversion of normal proteins |

#### Classification and Etiology

The conversion of the prion protein can occur via different mechanisms, dividing the disease into several distinct forms:

*   **Sporadic CJD:** This is the most common presentation of the disease, arising spontaneously without a clear external trigger.
*   **Transmitted (Iatrogenic) CJD:** Rarely, the disease can be transmitted through exposure to prion-infected human tissue. Documented sources of transmission include corneal transplants and administration of contaminated [[Somatotropes|human growth hormone]].
*   **Variant CJD (vCJD):** This is a special form of the disease directly related to human exposure to bovine spongiform encephalopathy, commonly known as "mad cow disease".
*   **Familial CJD:** Represents inherited forms of the disease caused by specific genetic mutations in the prion gene.

#### Morphology and Histopathology

*   **Microscopic Findings:** The hallmark histopathological feature is spongy degeneration (or spongiform change). This is characterized by the formation of multiple intracellular vacuoles within neurons and glial cells.
*   **Protein Deposition:** The misfolded proteins deposit as amyloid APr in the brain parenchyma.

#### Clinical Features

Patients with Creutzfeldt-Jakob disease typically present with a devastating and rapid clinical decline. 

*   **Dementia:** Characterized by rapidly progressive dementia.
*   **Motor Abnormalities:** Patients develop pronounced ataxia due to prominent cerebellar involvement.
*   **Startle Myoclonus:** Sudden, involuntary muscle jerks triggered by external stimuli (like a loud noise).
*   **Prognosis:** The disease is invariably fatal, typically resulting in death within less than one year of symptom onset.

#### Investigations and Diagnosis

*   **[[Electroencephalogram]] (EEG):** A classic and highly suggestive finding on EEG is the presence of periodic spike-wave complexes.
*   **Brain Biopsy / Autopsy:** Definitive diagnosis is often confirmed via histopathology showing the characteristic vacuolations (spongiform change).

***

**Mnemonic to remember CJD characteristics: "PRION"**
*   **P** - Progressive dementia that is extremely rapid.
*   **R** - Reflexes are exaggerated, presenting as startle myoclonus.
*   **I** - Iatrogenic transmission possible via corneal transplant or human growth hormone.
*   **O** - Only protein, no nucleic acid (DNA/RNA) present.
*   **N** - Neuron vacuolation leading to spongy degeneration.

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
