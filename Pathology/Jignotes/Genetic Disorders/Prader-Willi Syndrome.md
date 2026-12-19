---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 126
---
# Prader-Willi Syndrome

### Genetic Basis and Pathogenesis
Prader-Willi Syndrome is a classic example of a genetic disease resulting from an epigenetic phenomenon known as [[Genomic Imprinting]]. In healthy individuals, specific genes on Chromosome 15 are naturally subjected to parent-of-origin-specific transcriptional silencing. 
*   **Normal Physiology:** The maternal copy of the Prader-Willi gene region on Chromosome 15 is naturally imprinted (transcriptionally inactive/silenced) during Gametogenesis. Therefore, normal physiological function relies entirely on the active genes transcribed from the paternal Chromosome 15.
*   **Pathology:** The syndrome occurs when there is a complete loss of the functional, paternally derived alleles on Chromosome 15. 

This loss of function generally occurs via two distinct genetic mechanisms:
1.  **Paternal Deletion:** A Microdeletion on the paternally inherited Chromosome 15 accounts for approximately 70% of the cases. Because the maternal genes are naturally imprinted, the individual is left with no active functional copies of these genes.
2.  **Uniparental Disomy:** In about 20% to 25% of cases, the patient inherits two maternal copies of Chromosome 15 and zero paternal copies. Since both inherited copies are of maternal origin, they are both imprinted (inactive), leading to the exact same functional gene loss.

> [!warning] Diagram Alert
> flowchart showing the inheritance patterns of chromosome 15, illustrating normal imprinting versus paternal deletion and maternal uniparental disomy leading to Prader-Willi Syndrome

### Clinical Features
Patients with Prader-Willi Syndrome present with a highly characteristic constellation of clinical and physical signs:
*   **Hypotonia:** Noticeable early in infancy, often presenting as a "floppy baby".
*   **Intellectual Disability:** Varies from mild to moderate Mental retardation.
*   **Hyperphagia and [[Obesity]]:** A hallmark feature; children develop a profound, insatiable appetite (Hyperphagia) leading to extreme Obesity.
*   **Hypogonadism:** Underdeveloped gonadal structures and delayed puberty.
*   **Skeletal and physical anomalies:** Features include [[Short stature]] and abnormally small hands and feet. 

> **Mnemonic for Prader-Willi Syndrome:**
> **P**rader-Willi = **P**aternal deletion / **P**aternal loss.
> Patients are **P**lump (obese due to hyperphagia), have **P**roblems with learning (mental retardation), and **P**uny gonads (hypogonadism).

### Contrast with [[Angelman Syndrome]]
It is crucial to contrast Prader-Willi Syndrome with Angelman Syndrome, as both involve the exact same region on Chromosome 15 but demonstrate the opposite imprinting mechanisms. 

| Feature | Prader-Willi Syndrome | Angelman Syndrome |
| :--- | :--- | :--- |
| **Silenced (Imprinted) Allele** | Maternal allele is naturally silenced | Paternal allele is naturally silenced |
| **Pathologic Defect** | Loss of active Paternal gene (via deletion or maternal disomy) | Loss of active Maternal gene (via deletion or paternal disomy) (typically the UBE3A gene) |
| **Key Clinical Presentation** | Hyperphagia, Obesity, Hypogonadism, Hypotonia | "Happy puppet" appearance, Ataxia, [[Seizures]], inappropriate laughter |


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
