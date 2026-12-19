---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 98
---

# Autosomal Dominant Disorders

Autosomal Dominant Disorders are a major category of [[Mendelian disorders]] where the inheritance of a single mutated allele (in a heterozygous state) is sufficient to express the clinical phenotype. The responsible genetic defect is located on an autosome, meaning the trait affects males and females equally.

#### Core Principles and Pathogenesis
*   **Expression in Heterozygotes:** The disease manifests when the individual has one normal allele and one mutated allele. 
*   **Homozygous Dominant State:** In most cases, possessing two copies of the mutated allele (a homozygous dominant state) is incompatible with life, or it results in a much more severe form of the disease.
*   **Pathology:** Unlike [[autosomal recessive disorders]] which predominantly involve [[Adrenal Glands - Adrenogenital Syndrome#Enzyme Deficiencies|enzyme deficiencies]], autosomal dominant disorders characteristically involve defects in structural proteins (e.g., [[Alveolar-Capillary Membrane|collagen]], elastin, fibrillin) or membrane receptors.
*   **Age of Onset:** The onset of clinical symptoms is often delayed into adulthood, such as in [[Huntington's disease]].

> [!warning] Diagram Alert
> pedigree chart showing autosomal dominant inheritance pattern with vertical transmission and no skip generations

#### Clinical and Genetic Characteristics
*   **Transmission Pattern:** The disease is transmitted vertically from an affected parent to the offspring. 
*   **Skip Generations:** There are no skip generations; the trait appears in every generation.
*   **Risk of Inheritance:** An affected heterozygous parent has a 50% chance of passing the mutant gene to each child.
*   **De Novo Mutations:** Some cases arise from a new mutation (de novo) in the germ cells of the parents (often associated with increased paternal age); in these cases, the parents and prior siblings are unaffected, but the affected individual can transmit the disease to their offspring.

#### Key Genetic Concepts
Two important genetic principles are frequently observed in autosomal dominant disorders:
1.  **Incomplete Penetrance:** A person may inherit the mutant gene but not express the disease clinically. The genetic defect is present, but it skips clinical manifestation in that specific individual.
2.  **Variable Expressivity:** Individuals inheriting the exact same mutant gene may present with different severities or varying clinical features of the disease.

#### Examples of Autosomal Dominant Disorders
To easily remember the common autosomal dominant disorders, use the following mnemonic:

> **Mnemonic:** **"He Has A very DOMINANT Father"**
> *   **H** - Huntington's disease
> *   **H** - [[Hereditary spherocytosis]] (defect in ankyrin or spectrin of the RBC membrane)
> *   **A** - [[Achondroplasia]]
> *   **v** - [[Von Willebrand disease]]
> *   **v** - Von Hippel Lindau syndrome
> *   **D** - Dystrophia myotonica (Myotonic dystrophy)
> *   **O** - [[Osteogenesis Imperfecta]]
> *   **M** - Marfan's syndrome (defect in Fibrillin-1 gene on chromosome 15)
> *   **I** - Intermittent porphyria (Acute)
> *   **N** - [[Neurofibromatosis type 1]] and [[Neurofibromatosis type 2]]
> *   **A** - Adult polycystic kidney disease (ADPKD)
> *   **N** - (Noonan syndrome - *extra concept often grouped here*)
> *   **T** - [[Tuberous sclerosis]]
> *   **F** - [[Familial adenomatous polyposis]] (FAP) and [[Familial hypercholesterolemia]]

#### Comparison: Autosomal Dominant vs. Autosomal Recessive

| Feature | [[Autosomal Dominant]] | [[Autosomal Recessive]] |
| :--- | :--- | :--- |
| **Gene Expression** | Heterozygous state (or homozygous) | Homozygous state only (heterozygotes are carriers) |
| **Age of Onset** | Typically adulthood | Typically childhood |
| **Penetrance** | Incomplete penetrance is common | Complete penetrance is usual |
| **Skip Generations** | Absent (appears in every generation) | Present |
| **Pathology** | Structural protein defects or receptor defects | Enzyme deficiencies |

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
