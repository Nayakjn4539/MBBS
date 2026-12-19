---
status: pending
tags: []
subject: Biochemistry
topic: Inheritance
up: 758
---

# Autosomal Recessive

### Basic Principles of Autosomal Recessive Inheritance

Autosomal recessive inheritance dictates how certain genetic traits or diseases are passed from parents to offspring. The phenotype or character is controlled by a pair of alleles located on a specified area of the autosomes (non-sex chromosomes).

*   **Homozygous State Requirement:** A disease or trait is manifested *only* when an individual inherits two mutant (abnormal) alleles, one from each parent. 
*   **Heterozygous State (The Carrier):** If only one allele is abnormal while its counterpart is normal, the disease is not phenotypically expressed. These individuals are termed **carriers**. 
*   **Biochemical Example:** In the sickle cell trait, one beta-globin gene is normal and the other is mutated. The individual's red blood cells contain 50% normal hemoglobin and 50% abnormal hemoglobin S (HbS), rendering them carriers without the full manifestations of [[Sickle Cell Anemia|sickle cell anemia]].

### Key Characteristics of the Pedigree

When analyzing a family tree for an autosomal recessive disorder, several distinct patterns emerge:
*   **Horizontal Transmission:** Affected individuals are usually observed within a single generation (e.g., siblings in one sibship), rather than across multiple successive generations.
*   **Equal Sex Distribution:** Males and females are affected in equal proportions, as the defective gene is located on an autosome, not a sex chromosome.
*   **Consanguinity:** There is a markedly increased frequency of these diseases in the offspring of consanguineous marriages (close-cousin marriages). Consanguinity increases the probability that two carriers of the same rare mutant allele will mate. For example, the incidence of [[Phenylketonuria|phenylketonuria]] jumps from 1 in 25,000 in the general population to 13 in 25,000 among children of first-cousin marriages.

> [!warning] Diagram Alert
> Pedigree chart illustrating Autosomal Recessive inheritance showing horizontal transmission, carrier parents (half-shaded symbols), and consanguineous mating (double line between parents)

### Inheritance Probabilities

The transmission risk for an autosomal recessive trait depends heavily on the genetic makeup (genotype) of the parents. The chance factor applies independently to *each* pregnancy.

#### 1. Both Parents are Carriers (Heterozygous × Heterozygous)
When two carrier parents mate, the statistical probabilities for their offspring are:
*   **25% chance** of an affected child (inherits two mutant alleles).
*   **50% chance** of a carrier child (inherits one normal and one mutant allele).
*   **25% chance** of a completely normal child (inherits two normal alleles).

#### 2. One Parent is a Carrier, One is Normal (Heterozygous × Normal)
*   **0% chance** of an affected child.
*   **50% chance** of a carrier child.
*   **50% chance** of a normal child.
*(If an affected child is born to this couple, it indicates a new mutation occurred or the "normal" parent was actually a carrier.)*

#### 3. Pseudodominance (Homozygous Affected × Heterozygous Carrier)
*   If an individual who is homozygous for an autosomal recessive disorder marries a heterozygous carrier, there is a **50% chance** that their offspring will be affected.
*   Because the disease appears in successive generations (parent and child) and affects 50% of the offspring, the pedigree strongly resembles an autosomal dominant trait. This phenomenon is explicitly termed **pseudodominance**.

> [!warning] Diagram Alert
> Pedigree chart demonstrating pseudodominance where a fully affected parent and a carrier parent have a 50% chance of producing an affected child, mimicking vertical transmission

### Common Autosomal Recessive Disorders

Most [[inborn errors of metabolism]] are transmitted via an autosomal recessive pattern.

| Disorder | Estimated Incidence | Salient Features / Biochemical Defect |
| :--- | :--- | :--- |
| **[[Sickle Cell Anemia\|Sickle-cell anemia]]** | 1 : 100 (in Africans) | Severe life-threatening [[Definition and Classification of Anemia\|anemia]]; confers resistance to [[malaria]]; caused by a mutation in the beta-globin gene. |
| **[[Cystic fibrosis]]** | 1 : 2500 (in Caucasians) | Defective ion transport; results in severe lung infections and early death. |
| **Phenylketonuria (PKU)** | 1 : 2000 to 1 : 25000 | Causes mental retardation due to brain damage from accumulation of phenylalanine. |
| **[[Tay-Sachs disease]]** | 1 : 3000 (in Ashkenazi Jews) | Nervous system disorder causing [[blindness]] and [[paralysis]]. |
| **[[Albinism]]** | ~1 : 20,000 | Defect in melanin synthesis (often tyrosinase deficiency) leading to lack of pigmentation. |
| **[[Galactosemia]]** | Variable | Inability to metabolize galactose properly. |
| **[[alpha1-Antitrypsin deficiency]]** | 1 : 5000 | Leads to damage to the lungs ([[emphysema]]) and liver. |
| **Severe combined immunodeficiency disease (SCID)** | Rare | Highly defective immune system leading to early death. |

> **Mnemonic for common Autosomal Recessive disorders:**
> **"CAST P"** 
> * **C**ystic fibrosis
> * **A**lbinism / Alpha1-antitrypsin deficiency
> * **S**ickle cell anemia / SCID
> * **T**ay-Sachs disease
> * **P**henylketonuria (PKU)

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
