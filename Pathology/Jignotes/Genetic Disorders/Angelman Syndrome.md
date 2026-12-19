---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 127
---

# Angelman Syndrome

**Angelman Syndrome** is a classical neurogenetic disorder that perfectly exemplifies the genetic concept of [[genomic imprinting]]. It is characterized by severe neurologic and developmental abnormalities and is fundamentally caused by the loss of function of specific maternally inherited genes located on Chromosome 15.

### Pathogenesis and Genomic Imprinting
The underlying molecular defect in Angelman Syndrome revolves around the phenomenon of genomic imprinting, an epigenetic process where the expression of a gene depends on the parent of origin (transcriptional silencing of either the maternal or paternal copy during gametogenesis). 

In a normal individual, the specific gene associated with Angelman syndrome on Chromosome 15 is naturally imprinted (silenced) on the paternal allele, meaning only the maternal allele is transcriptionally active. Disease occurs when this active maternal allele is lost or inactivated. 

The loss of the functional maternal gene can occur via the following major mechanisms:
*   **Maternal Deletion:** A microdeletion of the maternal Chromosome 15 (specifically the 15q12 region) is the most common cause, accounting for approximately 70% of cases.
*   **Uniparental Disomy (Paternal):** Inheritance of two intact chromosomes from the father and none from the mother. Because both inherited copies are paternally imprinted (silenced), the individual has no active copy of the gene. This accounts for 20% to 25% of cases. 
*   **Gene Mutation:** Mutations occurring directly in the active maternal gene (such as the ubiquitin protein ligase gene).

> [!warning] Diagram Alert
> Flowchart demonstrating genomic imprinting on chromosome 15, comparing the pathogenesis of Angelman Syndrome via maternal deletion versus paternal uniparental disomy

### Clinical Features
Patients with Angelman Syndrome present with a highly characteristic clinical phenotype, historically earning the condition the moniker **Happy puppet syndrome**. 

The defining clinical manifestations include:
*   **Mental Retardation:** Severe intellectual and developmental disability is universally present.
*   **Inappropriate Laughter:** Patients exhibit a characteristically happy demeanor with frequent, unprovoked smiling and paroxysms of laughter.
*   **[[Seizures]]:** Onset of epilepsy and abnormal EEG findings are very common.
*   **Ataxia:** Uncoordinated voluntary movements, jerky gait, and balance disturbances. 
*   **Microcephaly:** Abnormally small head circumference that becomes more apparent as the child grows.

*Mnemonic to remember Angelman Syndrome:* 
**MAMA**
**M**aternally inherited active allele is lost
**A**ngelman syndrome
**M**ental retardation / **M**icrocephaly
**A**taxia / **A**lways laughing (Happy Puppet)

### Differential Comparison: Angelman vs. Prader-Willi Syndrome
Because both Angelman Syndrome and [[Prader-Willi Syndrome]] involve genetic aberrations on the exact same region of Chromosome 15, they are frequently tested together. They are the classic examples of how the parent of origin dictates the clinical phenotype. 

| Feature | Angelman Syndrome | Prader-Willi Syndrome |
| :--- | :--- | :--- |
| **Silenced (Imprinted) Allele** | Paternal | Maternal |
| **Defective/Deleted Allele** | Maternal | Paternal |
| **Uniparental Disomy** | Paternal Disomy | Maternal Disomy |
| **Alternate Name/Appearance** | Happy puppet syndrome | Small bird-like head |
| **Key Clinical Features** | Seizures, Ataxia, Inappropriate laughter, Microcephaly | Hyperphagia leading to [[Obesity]], Hypogonadism, Respiratory problems |
| **Neurological status** | Mental Retardation | Mental Retardation |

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
