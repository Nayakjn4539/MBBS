---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 99
---

# Autosomal Recessive Disorders

**Basic Principles and Genetics**
*   **Prevalence:** Autosomal recessive traits make up the largest category of [[Mendelian disorders]].
*   **Genetic Requirement:** These disorders manifest clinically only when **both alleles** at a given gene locus are mutated, meaning the affected individual is homozygous for the mutant allele.
*   **Carrier State:** Individuals with only one mutated allele (heterozygotes) are usually asymptomatic [[carriers]], as the single functional allele generally produces enough functional protein (usually about 50% of normal) to maintain a normal phenotype.

**Inheritance Pattern and Pedigree Features**
*   **Parental Status:** The trait does not usually affect the parents of the affected individual; both parents are typically asymptomatic carriers.
*   **Recurrence Risk:** Offspring of two carrier parents have a **25% chance** (1 in 4) of inheriting the trait with each pregnancy.
*   **Consanguinity:** If the mutant gene has a low frequency in the general population, there is a strong likelihood that the affected individual (proband) is the product of a consanguineous marriage.
*   **Generational Skipping:** The disease characteristically exhibits **skip generations**, appearing suddenly in the offspring of asymptomatic carrier parents.
*   **Sex Distribution:** Both males and females are affected equally, as the defective gene is located on an autosome.

> [!warning] Diagram Alert
> Pedigree chart demonstrating autosomal recessive inheritance with consanguinity and skipped generations

**Pathogenesis and Clinical Features**
*   **Molecular Basis:** The underlying pathology frequently involves mutations that result in **[[Adrenal Glands - Adrenogenital Syndrome#Enzyme Deficiencies|enzyme deficiencies]]**. This is in sharp contrast to [[autosomal dominant disorders]], which more commonly involve defects in structural proteins or receptors.
*   **Age of Onset:** Clinical symptoms typically present early in life, most commonly during **childhood**.
*   **Penetrance and Expressivity:** Autosomal recessive disorders usually demonstrate **complete penetrance**. Furthermore, the clinical expression of the genetic defect tends to be more uniform than what is typically observed in autosomal dominant diseases.

**Important Examples**
To easily recall the most common and important autosomal recessive disorders, use the following mnemonic:

**Mnemonic: ABCDEFGHI**
*   **A**: [[Ataxia telangiectasia]], [[Alpha 1 antitrypsin|Alpha-1 antitrypsin deficiency]], [[Alkaptonuria]]
*   **B**: [[Beta Thalassemia|Beta-Thalassemia]]
*   **C**: [[Congenital adrenal hyperplasia]], [[Cystic fibrosis]]
*   **D**: [[Sensorineural Deafness|Deafness]] (certain inherited forms)
*   **E**: [[Emphysema]] (secondary to Alpha-1 antitrypsin deficiency)
*   **F**: Friedreich's ataxia
*   **G**: [[Gaucher's disease]], [[Glycogen storage disorders]]
*   **H**: [[Hemochromatosis]], [[One-Carbon Metabolism|Homocystinuria]]
*   **I**: [[Inborn errors of metabolism]]

**Comparison: Autosomal Recessive vs. Autosomal Dominant Disorders**
| Feature | Autosomal Recessive | Autosomal Dominant |
| :--- | :--- | :--- |
| **Expression** | Homozygous state required | Expressed in heterozygous state |
| **Age of Onset** | Typically Childhood | Typically Adult |
| **Penetrance** | Complete | Incomplete |
| **Skip Generations** | Present | Absent |
| **Underlying Pathology** | Enzyme deficiencies | Structural protein defects |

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
