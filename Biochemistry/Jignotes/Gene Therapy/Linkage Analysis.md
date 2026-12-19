---
status: pending
tags: []
subject: Biochemistry
topic: Gene Therapy
up: 784
---

# Linkage Analysis

### Definition and Core Concept
Linkage analysis is a primary strategy in [[Oligodendroglioma#Molecular Genetics|molecular genetics]] used for mapping genes that cause or increase susceptibility to human diseases. It relies on tracing the transmission of a specific disease allele alongside nearby genetic markers through a pedigree. 

The fundamental concept behind this technique is genetic linkage and linkage disequilibrium. Genetic marker loci that are located physically close to the mutant gene on a chromosome tend to be inherited together through generations. Because of their close physical proximity, they rarely undergo recombination during meiosis and therefore consistently co-segregate with the putative disease trait.

### Methodology of Linkage Analysis
The process involves a systematic tracking of genetic traits across multiple generations to pinpoint the exact location of a defective gene.

1. **Family Selection:** Identify a pedigree (family) where the disease or trait of interest is visibly segregating.
2. **Marker Assessment:** Assess and genotype specific genetic marker loci (such as single nucleotide polymorphisms or microsatellites) in both affected and unaffected family members. 
3. **Co-segregation Tracking:** Analyze the data to determine which markers consistently co-segregate (are inherited together) with the disease phenotype.
4. **Locus Definition:** Define a panel of marker loci that narrows down the precise physical chromosomal location of the target gene.
5. **Localization and Cloning:** Once the chromosomal region is heavily restricted, the targeted disease allele is localized and eventually cloned for further molecular characterization.

> [!warning] Diagram Alert
> flowchart showing the stepwise process of linkage analysis from pedigree selection to the final cloning of the disease allele

### Applications in Medical Genetics
Linkage analysis serves as a cornerstone for modern genetic mapping and diagnostics:
* **Mapping Monogenic traits:** Highly effective for localizing genes responsible for classical single-gene Mendelian disorders.
* **Complex Disease Susceptibility:** Helps in the identification of susceptibility genes that contribute to complex polygenic disorders and multifactorial disorders.
* **Polymorphism Detection:** Enables the detection of characteristic DNA polymorphism patterns linked to specific disorders within a family.
* **Gene Discovery:** Facilitates the positional cloning of previously unknown disease-causing genes.

### Role of the HapMap Project
The HapMap Project greatly facilitates modern genetic mapping strategies, including linkage analysis and genome-wide association studies. 
* It characterizes blocks of adjacent single nucleotide polymorphisms that are inherited together as haplotypes. 
* By genotyping highly specific Tag SNPs, researchers can track entire haplotype blocks. 
* This significantly reduces the cost, time, and statistical workload required to map a disease allele.

### Mnemonic
To easily remember the core components and goals of Linkage Analysis, remember to **L O C A T E**:
* **L**inkage disequilibrium is the basis
* **O**bserve pedigrees (affected families)
* **C**o-segregation of markers and disease
* **A**ssess genetic marker loci
* **T**arget the disease allele
* **E**xact gene cloning

### Summary Characteristics

| Feature | Characteristics |
| :--- | :--- |
| **Primary Goal** | Localization and cloning of a disease allele |
| **Underlying Principle** | Linkage disequilibrium and genetic co-segregation |
| **Study Population** | Affected families and their pedigree |
| **Major Tools Used** | Genetic marker loci, Single nucleotide polymorphisms, Tag SNPs |
| **Primary Utility** | Tracking monogenic traits and mapping polygenic disorders |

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
