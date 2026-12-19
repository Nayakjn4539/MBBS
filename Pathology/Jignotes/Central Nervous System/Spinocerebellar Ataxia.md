---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1058
---
# Spinocerebellar Ataxia

### Overview of Spinocerebellar Degenerations
Spinocerebellar Ataxias (SCAs) represent a heterogeneous group of neurodegenerative disorders that primarily affect the [[cerebellum]] and the spinal cord. These conditions are clinically characterized by progressive gait ataxia, dysarthria, and deteriorating motor coordination. The overarching pathology involves the degeneration of [[spinocerebellar tracts]], peripheral axons, and myelin sheaths.

### Pathogenesis and Genetics
Most forms of Spinocerebellar Ataxia are caused by [[Genetic Disorders#Trinucleotide Repeat Mutations|trinucleotide repeat mutations]]. These mutations are dynamic, meaning the degree of amplification can increase during gametogenesis, leading to **anticipation** (worsening of disease severity and earlier age of onset in successive generations).

#### Autosomal Dominant Spinocerebellar Ataxias (Polyglutamine Diseases)
Many SCAs are inherited in an autosomal dominant pattern and are caused by expansions of a CAG repeat in the coding regions of specific genes. The CAG codon codes for glutamine, resulting in the production of misfolded proteins with toxic polyglutamine tracts.

| Disease Subtype | Gene Mutated | Locus | Protein Product | Nucleotide Repeat | Normal Repeat Count | Pathogenic Repeat Count |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Spinocerebellar Ataxia Type 1 (SCA1)** | ATXN1 gene | 6p23 | Ataxin-1 | CAG repeat | 6–44 | >39 |
| **Spinocerebellar Ataxia Type 2 (SCA2)** | ATXN2 gene | 12q24.1 | Ataxin-2 | CAG repeat | 13–33 | >31 |

---

### Friedreich Ataxia
[[Friedreich Ataxia]] is the most common inherited spinocerebellar ataxia and presents with distinct genetic and clinical characteristics compared to the dominant SCAs. 

#### Genetics and Molecular Pathology
*   **Inheritance:** Autosomal recessive inheritance
*   **Mutation:** Expansion of an unstable GAA repeat in the frataxin gene.
*   **Mechanism of Injury:** 
    *   Frataxin is an essential protein for mitochondrial iron regulation.
    *   Loss of frataxin function leads to pathological iron buildup within [[mitochondria]].
    *   This excess iron generates reactive oxygen species, leading to severe free radical damage and subsequent death of neurons.

#### Morphologic Features
The hallmark of the disease is the progressive degeneration of multiple structures within the central nervous system and [[peripheral nervous system]]:
*   **Cerebellum:** Degeneration of cerebellar cortex leads to profound ataxia.
*   **Spinal Cord:** 
    *   Degeneration of the spinocerebellar tracts and dorsal columns.
    *   Degeneration of the lateral corticospinal tracts.
*   **Peripheral Nerves:** Loss of peripheral sensory axons and myelin sheaths.

> [!warning] Diagram Alert
> Cross-section of the spinal cord highlighting the degeneration of the dorsal columns, spinocerebellar tracts, and lateral corticospinal tracts seen in Friedreich Ataxia.

#### Clinical Manifestations
*   **Neurological Signs:**
    *   Presents in early childhood.
    *   Gait ataxia and dysarthria (from cerebellar and spinocerebellar tract involvement).
    *   Loss of vibratory sense and proprioception (from dorsal column degeneration).
    *   Muscle weakness in the lower extremities and spastic paresis (from lateral corticospinal tract involvement).
    *   Loss of deep tendon reflexes (from peripheral nerve degeneration).
    *   Patients typically become wheelchair-bound within a few years of onset.
*   **Cardiac Associations:** 
    *   Highly associated with [[hypertrophic cardiomyopathy]].
    *   Cardiac dysfunction is a major cause of morbidity and the leading cause of death in these patients.

---

### High-Yield Mnemonics

**Mnemonic for Trinucleotide Repeats in Ataxias:**
*   **CAG** = **C**erebellar **A**taxia **G**enes (Most autosomal dominant SCAs are CAG repeats).
*   **GAA** = **G**ait **A**taxia **A**lways / **F**rat**A**xin (Friedreich's ataxia is a GAA repeat). 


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
