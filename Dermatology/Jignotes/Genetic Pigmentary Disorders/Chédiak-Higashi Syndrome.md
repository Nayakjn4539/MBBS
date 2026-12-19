---
status: pending
tags: []
subject: Dermatology
topic: Genetic Pigmentary Disorders
up: 223
---

# Chédiak-Higashi Syndrome

### Etiology and Pathogenesis
Chédiak-Higashi syndrome (CHS) is a rare, life-threatening autosomal recessive disorder characterized by severe immunologic and pigmentary abnormalities. 

| Feature | Details |
| :--- | :--- |
| **Inheritance Pattern** | Autosomal recessive inheritance |
| **Mutated Genes** | LYST gene or CHS1 gene |
| **Core Defect** | Impaired phagolysosome fusion |
| **Cellular Mechanism** | Disruption in lysosome trafficking and size regulation, leading to the formation of giant intracellular granules |

### Clinical Features
The clinical presentation of Chédiak-Higashi syndrome spans multiple organ systems, with prominent features categorized as follows:

*   **Pigmentary Abnormalities:** Patients present with oculocutaneous albinism (silvery hair, pale skin, and light-colored eyes) due to the presence of giant melanosomes that fail to distribute melanin properly.
*   **Immunologic Deficits:** Individuals suffer from severe recurrent infections. This is caused by defective degranulation and chemotaxis in [[Leukocyte Classification#Neutrophils|neutrophils]] and other immune cells.
*   **Neurologic Complications:** If patients survive into adulthood, they inevitably develop progressive neurologic involvement. Manifestations include [[Vascular Dementia|dementia]], spinocerebellar impairment, parkinsonism, and spastic paraparesis.

### The Accelerated Phase
Approximately 85% of patients with Chédiak-Higashi syndrome progress to a fatal, lymphoma-like "accelerated phase" during infancy or childhood.
*   **Pathology:** This phase is identified as [[hemophagocytic lymphohistiocytosis]] (HLH).
*   **Trigger:** It is driven by unfettered proliferation of [[lymphocytes]] and relates to a deficiency in cytotoxic T lymphocyte (CTL) cytotoxicity.
*   **Symptoms:** Clinical hallmarks of this phase include high [[fever]], [[Definition and Classification of Anemia|anemia]], [[neutropenia]], [[Chronic Liver Disease\|hepatosplenomegaly]], and generalized lymphadenopathy.

### Investigations and Laboratory Findings
Diagnosis is heavily reliant on hematological evaluation:
*   **Peripheral smear:** The hallmark diagnostic finding is the presence of giant granules within neutrophils. 
*   **Other Cell Lines:** Giant, azurophilic intracellular granules are also pathologically observed in [[platelets]], [[Neutrophil Structure and Function|eosinophils]], [[basophils]], and [[monocytes]].

> [!warning] Diagram Alert
> A peripheral blood smear illustrating a neutrophil containing massive, abnormal, azurophilic giant granules compared to a normal neutrophil

### Treatment and Management
*   **Primary Therapy:** [[Hematopoietic Growth Factors|Hematopoietic stem cell transplantation]] (HSCT) is the definitive treatment. It must be performed *before* the onset of the accelerated phase to be lifesaving and to prevent recurrent infections.
*   **Prognosis limitation:** While HSCT cures the hematologic and immunologic defects, it unfortunately does *not* prevent the progressive adult-onset neurologic complications.

### Mnemonic
To easily remember the key high-yield facts of Chédiak-Higashi Syndrome, use the mnemonic **CHEDIAK**:
*   **C** - **C**HS1 / LYST gene mutation
*   **H** - **H**LH (Hemophagocytic lymphohistiocytosis - the accelerated phase)
*   **E** - **E**xtra-large granules in neutrophils
*   **D** - **D**efective phagolysosome fusion
*   **I** - **I**nfections (severe and recurrent)
*   **A** - **A**lbinism (Oculocutaneous)
*   **K** - **K**iller T-cell defect (CTL cytotoxicity deficiency)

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
