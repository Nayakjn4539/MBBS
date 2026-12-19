---
status: pending
tags: []
subject: Pathology
topic: Diseases Of Infancy And Childhood
up: 344
---

# PhenylKetonuria

### Phenylketonuria (PKU)

#### Definition and Genetics
*   **Phenylketonuria** is a prototypic **[[Inborn errors of metabolism|inborn error of metabolism]]**.
*   It is inherited as an **autosomal recessive trait**.
*   The disease manifests only when there are mutations in both alleles of the **PAH gene**.
*   Over 500 mutant alleles of the PAH gene have been identified, resulting in varying degrees of [[Neuronal Storage Diseases|enzyme deficiency]].

#### Biochemical Abnormality
*   The core metabolic defect in PKU is the inability to convert the essential amino acid **[[phenylalanine]]** into **[[tyrosine]]**.
*   In normal children, less than 50% of dietary phenylalanine intake is required for **protein synthesis**.
*   The remaining excess phenylalanine is typically converted to tyrosine by the **phenylalanine hydroxylase system**.
*   A lack of functional **[[phenylalanine hydroxylase]] (PAH)** blocks this metabolic pathway.
*   As a result of this block, minor shunt pathways come into play, yielding several off-pathway metabolites (such as phenylketones) that accumulate in the body.

> [!warning] Diagram Alert
> Flowchart illustrating the normal metabolism of phenylalanine into tyrosine via the phenylalanine hydroxylase enzyme, and the metabolic block in PKU leading to the accumulation of off-pathway metabolites.

#### Clinical Features and Variants
The clinical spectrum of PAH gene mutations varies based on the amount of residual PAH activity:

1.  **Classic PKU**: 
    *   Caused by severely reduced PAH activity.
    *   Characterized by markedly elevated **blood phenylalanine levels**.
    *   Leads to severe neurologic damage and **[[Somatotropes|intellectual disability]]** if not treated early.
2.  **Mild Disease**: 
    *   Present in infants who retain up to 6% of residual PAH activity.
3.  **Benign hyperphenylalaninemia**: 
    *   Caused by mutations that result in only modest elevations of blood phenylalanine levels.
    *   *Crucially, it is not associated with neurologic damage*.
    *   These individuals may yield positive results on **neonatal screening tests** but will not develop the clinical stigmata of classic PKU.

| Feature | Classic PKU | Benign Hyperphenylalaninemia |
| :--- | :--- | :--- |
| **PAH Activity** | Severely reduced | Modestly reduced |
| **Serum Phenylalanine Levels** | Markedly elevated (typically ≥5 times normal) | Modestly elevated |
| **Neurologic Damage** | Severe (e.g., intellectual disability) | Absent |
| **Screening Test Result** | Positive | Positive |

#### Diagnosis and Screening
*   **Neonatal screening programs** are critical for the early diagnosis of PKU, allowing for prompt dietary intervention to prevent early death and intellectual disability.
*   Because there are numerous disease-causing alleles (>500) of the PAH gene, a primary **molecular diagnosis** is generally not feasible.
*   The primary diagnostic modality is the measurement of **serum phenylalanine levels**. 
*   *Diagnostic threshold:* In classic PKU, serum phenylalanine levels are typically five-fold or more above the normal reference range, which differentiates it from benign hyperphenylalaninemia.
*   Once the biochemical diagnosis is firmly established, specific mutation analysis can be performed to identify the exact genetic defect. This step is essential for subsequent **carrier testing** of at-risk family members.

#### Mnemonic
To easily recall the core concepts of PKU, remember **"PKU"**:
*   **P** - **Phenylalanine hydroxylase** deficiency causes **Phenylalanine** accumulation.
*   **K** - **K**now the levels (Diagnosis requires testing serum phenylalanine levels, not initial molecular testing due to 500+ mutations).
*   **U** - **U**ntreated disease leads to severe neurologic damage (requires strict dietary control).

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
