---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 125
---

# Genomic Imprinting

**Definition & Basic Concept**
*   Genomic imprinting is an epigenetic phenomenon characterized by the **transcriptional silencing** of either the paternal or maternal copy of certain genes.
*   This silencing typically occurs through chemical modifications such as DNA methylation during gametogenesis.
*   As a result of imprinting, only **one functional copy** (1 functioning allele + 1 non-functioning allele) of the gene exists in the individual.

**Pathogenesis of Imprinting Disorders**
Disease manifests when the single functional (non-imprinted) allele is lost or rendered defective. The two primary mechanisms of loss include:
1.  **Deletion:** The functional chromosome segment is deleted, leaving only the transcriptionally silenced (imprinted) gene.
2.  **Uniparental disomy**: An individual inherits both copies of a chromosome pair from *one* parent, meaning both alleles are naturally silenced by imprinting, and no functional copy is present.

> [!warning] Diagram Alert
> flowchart demonstrating the mechanism of genomic imprinting showing normal maternal and paternal inheritance versus deletion and uniparental disomy

---

### Classic Imprinting Disorders: Chromosome 15
The most heavily tested examples of genomic imprinting involve microdeletions or disomies on **Chromosome 15**. Depending on the parent of origin for the defect, it gives rise to two distinct clinical syndromes: [[Prader-Willi syndrome]] and [[Angelman syndrome]].

#### 1. Prader-Willi Syndrome (PWS)
*   **Normal Physiology:** The implicated genes (e.g., *SNORP gene*) are normally silenced on the maternal chromosome. Thus, humans rely on the functional paternal copy.
*   **Genetics of PWS:** Occurs when the functional **paternal allele is lost**.
    *   *Paternal Deletion:* Accounts for ~70% of cases.
    *   *Maternal Uniparental Disomy:* The patient inherits two maternal copies of Chromosome 15 (both are silenced), leaving zero functional copies.
*   **Clinical Features:**
    *   Small, bird-like head.
    *   Hyperphagia leading to severe obesity.
    *   Mental retardation.
    *   Short lifespan and respiratory problems.

#### 2. Angelman Syndrome (AS)
*   **Normal Physiology:** The implicated gene (*UBE3A gene*) is normally silenced on the paternal chromosome. Thus, humans rely on the functional maternal copy.
*   **Genetics of AS:** Occurs when the functional **maternal allele is lost**.
    *   *Maternal Deletion:* Accounts for ~70% of cases.
    *   *Paternal Uniparental Disomy:* The patient inherits two paternal copies of Chromosome 15 (both are silenced), accounting for 20-25% of cases.
*   **Clinical Features:**
    *   Also known as **"Happy puppet syndrome"**.
    *   Inappropriate laughter.
    *   [[Seizures]] and Ataxia.
    *   Microcephaly and severe mental retardation.

---

### Comparative Summary Table

| Feature | Prader-Willi syndrome | Angelman syndrome |
| :--- | :--- | :--- |
| **Imprinted (Silenced) Allele** | Maternal | Paternal |
| **Defective / Deleted Allele** | Paternal | Maternal |
| **Uniparental Disomy type** | Maternal Disomy | Paternal Disomy |
| **Gene Involved** | *SNORP gene* | *UBE3A gene* |
| **Key Clinical Signs** | Obesity, Hyperphagia, Bird-like head | Inappropriate laughter, Seizures, Ataxia |

> **Mnemonic for quick recall:**
> *   **P**rader-Willi = **P**aternal deletion (Maternal is imprinted/silent).
> *   **A**ngelman = **M**aternal deletion (Paternal is imprinted/silent) -> Think "**M**ama's **A**ngel".

---

### Other Implications of Genomic Imprinting
*   **Parent-of-origin effects:** The importance of imprinting extends beyond rare [[chromosomal disorders]]. It strongly influences the transmission and phenotypic manifestation of inherited diseases such as [[Huntington's Disease|Huntington disease]] and [[myotonic dystrophy]].
*   **Tumorigenesis:** Abnormal imprinting and epigenetic silencing play a crucial role in the development of certain neoplasms.

### Diagnosis of Imprinting Disorders
*   **Molecular diagnosis:** Based on the assessment of the methylation status of marker genes to confirm the underlying epigenetic silencing.
*   **[[Fluorescence in situ hybridization]] (FISH):** Widely used to detect structural chromosomal deletions.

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
