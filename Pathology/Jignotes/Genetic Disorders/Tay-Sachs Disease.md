---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 106
---

# Tay-Sachs Disease

**Tay-Sachs Disease** is a severe, fatal genetic disorder classified under the broader category of [[lysosomal storage diseases]]. Specifically, it is the most common form of a subgroup of disorders known as GM2 gangliosidoses. 

#### Etiology and Genetics
*   **Inheritance Pattern:** Autosomal recessive inheritance.
*   **Defective Gene:** Mutations in the *HEXA* gene located on chromosome 15.
*   **Enzyme Deficiency:** Severe deficiency of the alpha-subunit (α-subunit) of the lysosomal enzyme hexosaminidase A.
*   **Accumulating Metabolite:** GM2 ganglioside.
*   **Epidemiology:** The disease is especially prevalent among Ashkenazi Jews (those of Eastern European origin), in whom the carrier rate is approximately 1 in 30.

#### Pathogenesis
The degradation of GM2 gangliosides requires three distinct polypeptides encoded by three separate genes. A mutation in the *HEXA* gene disrupts the proper folding of the α-subunit. 
1. The misfolded mutant protein induces the unfolded protein response.
2. Because the protein cannot be stabilized, it undergoes rapid proteasomal degradation.
3. The lack of functional hexosaminidase A prevents the catabolism of GM2 ganglioside, leading to its toxic accumulation within the [[lysosomes]] of various tissues, most notably the [[central nervous system]] and the [[retina]].
4. Progressive accumulation destroys the affected neurons, triggers proliferation of microglia, and leads to severe neurologic impairment.

> [!warning] Diagram Alert
> Flowchart depicting the pathogenesis of Tay-Sachs disease starting from the HEXA gene mutation to the accumulation of GM2 ganglioside in lysosomes and subsequent neuronal death

#### Clinical Features
Infants with Tay-Sachs Disease typically appear completely normal at birth, but symptoms manifest relentlessly as metabolite accumulation reaches toxic thresholds.
*   **Onset:** Clinical signs usually begin within the first 6 months of life.
*   **Neurologic decline:** Patients exhibit severe [[Somatotropes|intellectual disability]] (mental retardation), motor weakness, and extreme flaccidity.
*   **Ocular findings:** Progressive blindness occurs, accompanied by a pathognomonic cherry-red spot in the [[macula]] of the eye.
*   **Prognosis:** The disease is universally fatal, usually causing death by 2 to 3 years of age.

#### Morphologic and Histopathologic Features
Tissue examination reveals the hallmark signs of intracellular storage and subsequent cellular destruction.

**Light Microscopy:**
*   Affected neurons throughout the central nervous system, autonomic nervous system, and retina are markedly enlarged and ballooned.
*   The neuronal cytoplasm is filled with fine vacuoles, which are actually markedly distended lysosomes containing the accumulated [[gangliosides]].
*   **Special Stains:** The accumulated lipid material in the vacuoles stains positively with fat stains such as oil red O and Sudan black B.

**Electron Microscopy (EM):**
*   Reveals prominent lysosomes containing distinctive whorled configurations.
*   These concentric, lamellated myelin figures are characteristically described as having an **onion-skin appearance**.

**Retinal Pathology (The Cherry-Red Spot):**
*   The ganglion cells at the margins of the macula become heavily swollen with GM2 ganglioside.
*   This cellular swelling produces a distinct pale ring around the macula.
*   The normal red color of the macular choroid is accentuated by the stark contrast against this surrounding pallor, creating the classic cherry-red spot visible on fundoscopy.

> [!warning] Diagram Alert
> Microscopic image of a ballooned neuron filled with cytoplasmic vacuoles next to an electron micrograph showing the characteristic onion-skin appearance of the lysosomes

#### Summary Table: Key Features of Tay-Sachs Disease

| Feature | Description |
| :--- | :--- |
| **Defective Enzyme** | Hexosaminidase A (α-subunit) |
| **Accumulating Substrate** | GM2 ganglioside |
| **Genetics** | [[Autosomal recessive]], *HEXA* gene on chromosome 15 |
| **High-Risk Population** | Ashkenazi Jews |
| **Key Clinical Signs** | Severe intellectual disability, blindness, motor weakness, early death |
| **Fundoscopy** | Cherry-red spot in the macula |
| **Electron Microscopy** | Onion-skin appearance of lysosomes |

#### Easy to Remember Mnemonic
To easily recall the core features of the disease, use the mnemonic **TAYSACHS**:

*   **T** - **T**ay-Sachs
*   **A** - **A**utosomal recessive 
*   **Y** - **Y**oung onset (infancy) 
*   **S** - **S**pot in macula (cherry-red spot) 
*   **A** - **A**shkenazi Jews 
*   **C** - **C**NS abnormalities (mental retardation, motor weakness) 
*   **H** - **H**exosaminidase A deficiency 
*   **S** - **S**kin-like whorls on EM (onion-skin appearance)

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
