---
status: pending
tags: []
subject: Biochemistry
topic: Inheritance
up: 761
---

# Mitochondrial Inheritance

### Basic Concept & Characteristics

Mitochondrial inheritance, also known as [[cytoplasmic inheritance]] or matrilineal inheritance, refers to the transmission of traits encoded by genes located in the [[mitochondrial DNA]] (mtDNA). It follows a strictly non-Mendelian inheritance pattern.

*   **Maternal Transmission:** An affected mother transmits the disease to **all** of her offspring (both sons and daughters).
*   **Male Dead-End:** An affected father will **never** transmit the disease to his offspring. Transmission of mitochondrial genes ends with the son.
*   **Biological Basis:** During fertilization, the ovum (which is large) contributes virtually all the [[mitochondria]] to the zygote. The spermatozoa contain very few mitochondria, and the few sperm-derived mitochondria that enter the egg are actively targeted for degradation by maternal phagosomes. 

> [!warning] Diagram Alert
> pedigree chart showing mitochondrial inheritance pattern where an affected mother passes the trait to all offspring, and an affected father passes it to none

### Unique Features of Mitochondrial DNA (mtDNA)

Human mitochondria contain 2–10 copies of a small circular double-stranded DNA molecule. It accounts for about 1% of total cellular DNA and codes for 13 protein subunits of the [[electron transport chain]], 22 mitochondrial tRNAs, and 2 rRNAs.

**High Mutation Rate:** 
The mutation rate of mtDNA is 5 to 10 times higher than that of nuclear DNA due to the following vulnerabilities:
*   Absence of protective [[histones]].
*   Absence of [[introns]].
*   Lack of effective [[DNA repair mechanisms]].
*   Constant exposure to oxygen free radicals (ROS) generated during [[Oxidative Phosphorylation|oxidative phosphorylation]] within the mitochondrion.

### Heteroplasmy vs. Homoplasmy

Because a single cell contains hundreds of mitochondria and thousands of mtDNA copies, mutations can distribute unevenly during cell division.

*   **Heteroplasmy:** Defined as the presence of both normal and mutant mtDNA in varying proportions within different cells of the same individual. 
    *   *Clinical Significance:* Explains the highly variable expressivity and varying degrees of disease severity among individuals (even within the same family). Tissues with a high proportion of mutant mitochondria will display a severe phenotype, whereas those with mostly wild-type mitochondria remain essentially normal.
*   **Homoplasmy:** Occurs when all mitochondrial genomes within a cell or tissue are identical (either all wild-type or all mutant). 
    *   *Clinical Significance:* Associated with specific conditions like Leber's hereditary optic neuropathy and [[sensorineural deafness]].

### Major Mitochondrial Disorders

Diseases caused by mitochondrial genome defects typically affect tissues with high energy demands, such as the central nervous system, skeletal muscle, heart, and eyes.

1. **Leber's Hereditary Optic Neuropathy (LHON)**
   *   **Defect:** Single base mutation altering an arginine to histidine in the NADH Coenzyme Q reductase (Complex I of the electron transport chain).
   *   **Features:** Maternally inherited, typically homoplasmic. Causes sudden-onset blindness in early adulthood due to optic nerve death, and is sometimes accompanied by cardiac conduction defects.

2. **MELAS (Mitochondrial Encephalomyopathy, Lactic Acidosis, and Stroke-like episodes)**
   *   **Defect:** Mutation in the mitochondrial gene encoding tRNA leucine.
   *   **Features:** Presents with [[Metabolic Acidosis\|lactic acidosis]], stroke-like episodes, seizures, [[Muscular Dystrophy\|myopathy]], and [[Vascular Dementia|dementia]].

3. **MERRF (Myoclonic Epilepsy and Ragged Red Fiber disease)**
   *   **Defect:** Mutation in the mitochondrial gene encoding tRNA lysine.
   *   **Features:** Myoclonic epilepsy, myopathy with characteristic ragged red fibers on muscle biopsy, and dementia. 

4. **Exceptions (Mitochondrial Diseases Lacking Maternal Inheritance)**
   *   Certain mitochondrial diseases arise mostly from spontaneous somatic deletions/mutations rather than maternal inheritance.
   *   Examples include **Kearns-Sayre syndrome (KSS)** and **Pearson syndrome**.

> **Mnemonic for highly tested Mitochondrial Diseases:**
> **M**itochondria **M**ake **L**ife **P**ossible
> **M** = **MELAS**
> **M** = **MERRF**
> **L** = **Leber's hereditary optic neuropathy (LHON)**
> **P** = **Pearson syndrome**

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
