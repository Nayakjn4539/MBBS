---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 100
---

# X-Linked Disorders

All sex-linked genetic conditions are considered **X-linked disorders**, as virtually all of them are linked to the X chromosome and the vast majority follow a recessive inheritance pattern. While a few genes are located in the male-specific region of the Y chromosome, they are exclusively related to spermatogenesis. Mutations in these Y-linked genes typically result in infertility, which inherently prevents the transmission of Y-linked inheritance to offspring. 

#### X-Linked Recessive Disorders (XLR)
These disorders constitute the most common form of sex-linked genetic diseases and include almost all well-known examples of X-linked conditions.

*   **Mechanism of Inheritance**:
    *   Since males possess only one X chromosome (XY), they are hemizygous for X-linked genes. Consequently, a single mutant recessive gene on the X chromosome will always be fully expressed in males.
    *   Females possess two X chromosomes (XX). A female with one normal allele and one mutant allele acts as a **heterozygous carrier** and usually does not express the full disease phenotype.
    *   Because of this genetic distribution, the clinical manifestation of the disease is overwhelmingly more common in males than in females (M > F).
*   **The Role of Lyonization (X-Inactivation)**:
    *   In normal females, one of the two X chromosomes is randomly and permanently inactivated in every somatic cell during early embryonic development, condensing to form a **[[Chromosomal Sex|Barr body]]**.
    *   Due to this random inactivation, a **heterozygous female** will have a mosaic of cells—some expressing the normal allele and others expressing the mutant allele. This can lead to a partial or mild expression of the disease.
    *   A classic clinical illustration of this is **Glucose-6-phosphate dehydrogenase (G6PD) deficiency**. In female carriers, a portion of the red blood cells lacks the G6PD enzyme due to the inactivation of the normal allele. These specific red cells are prone to drug-induced hemolysis. However, because a significant proportion of red cells remains normal, the severity of hemolytic reactions in carrier females is typically much milder than in fully deficient hemizygous males.

**Common Examples of X-Linked Recessive Disorders**
To easily recall the most frequently tested XLR disorders, use the following mnemonic:
*Mnemonic*: **L**ady **H**ardinge **C**ollege **G**irls **D**on't **C**are **A**bout **F**oolish **W**ords.
*   **L**: **[[Lesch-Nyhan syndrome]]**
*   **H**: **[[Hemophilia A]]** and **[[Hemophilia B]]**
*   **C**: **[[Color blindness]]**
*   **G**: **Glucose-6-phosphate dehydrogenase (G6PD) deficiency**
*   **D**: **[[Duchenne muscular dystrophy]]**
*   **C**: **[[Chronic Granulomatous Disease]]**
*   **A**: **Agammaglobulinemia** (Bruton's)
*   **F**: **[[Lysosomal Storage Diseases|Fabry's disease]]**
*   **F**: **[[Genetic Disorders|Fragile X syndrome]]**
*   **W**: **[[Wiskott-Aldrich syndrome]]**

*(Note: **[[Diabetes insipidus]]** is also an important XLR disorder.)*

#### X-Linked Dominant Disorders (XLD)
*   **Mechanism of Inheritance**:
    *   These are exceptionally rare genetic conditions.
    *   A single mutant allele on the X chromosome is sufficient to cause the disease, meaning both males and heterozygous females will be clinically affected.
    *   **Transmission Pattern**: An affected mother has a 50% chance of transmitting the disease to any of her offspring (both sons and daughters). An affected father, however, will transmit the disease to **all his daughters** (since they must inherit his only X chromosome) but **none of his sons** (who inherit his Y chromosome).

**Common Examples of X-Linked Dominant Disorders**
*Mnemonic*: **RAVI**.
*   **R**: **Rett's syndrome**
*   **A**: **[[Alport syndrome]]** (While this disease can follow various inheritance patterns, the X-linked dominant form is the most common)
*   **V**: **Vitamin D resistant rickets**
*   **I**: **[[Incontinentia pigmenti]]**

#### Summary Comparison of X-Linked Inheritance

| Feature | X-Linked Recessive Inheritance | X-Linked Dominant Inheritance |
| :--- | :--- | :--- |
| **Incidence** | Much more common in males (M > F) | Extremely rare; females frequently affected |
| **Expression in Females** | Usually asymptomatic carriers; may show partial expression due to **Lyonization** | Fully expressed even if only one mutant allele is present |
| **Father-to-Son Transmission** | Absent | Absent |
| **Affected Father Transmission** | All daughters become obligate carriers | All daughters are fully affected |
| **Affected Mother Transmission** | 50% of sons affected, 50% of daughters become carriers | 50% of sons affected, 50% of daughters affected |

> [!warning] Diagram Alert
> Pedigree charts illustrating and contrasting the transmission patterns of X-linked recessive versus X-linked dominant inheritance across multiple generations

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
