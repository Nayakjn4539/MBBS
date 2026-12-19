---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1051
---


# Prion Diseases (Transmissible Spongiform Encephalopathies)

### Overview and Definition
Prion Diseases are a unique group of fatal neurodegenerative conditions caused by the accumulation of misfolded Prion Proteins. Unlike other infectious agents such as viruses or bacteria, these proteinaceous infectious particles entirely lack [[Nucleic Acids|nucleic acid]], meaning they contain no DNA or RNA. Dr. Stanley Prusiner was awarded the Nobel Prize in Medicine for his groundbreaking discovery of these Prion Proteins.

### Pathogenesis and Molecular Basis
The development of Prion Diseases centers around a dramatic structural alteration in the Prion Protein naturally found in the body:
*   **Normal State:** Under normal physiological conditions, the Prion Protein is expressed in CNS neurons in a normal alpha-helical configuration, designated as PrPc.
*   **Pathologic State:** The disease arises when there is a conformational change of this normal protein into an abnormal, misfolded beta-pleated conformation, designated as PrPsc. 
*   **The Vicious Cycle:** This pathologic beta-pleated conformation is completely resistant to enzymatic degradation. Once formed, the abnormal PrPsc physically interacts with normal PrPc molecules and triggers their conversion into the misfolded pathologic form, resulting in a continuous, unstoppable vicious cycle.
*   **Amyloid Deposition:** These misfolded proteins eventually accumulate and deposit as Amyloid (specifically APr or APrP amyloid) within the tissues of the Central Nervous System.

> [!warning] Diagram Alert
> flowchart showing the conversion of normal PrPc to abnormal PrPsc and the resulting vicious cycle of prion accumulation

### Modes of Acquisition
The conversion to the pathologic PrPsc form can occur via three distinct mechanisms:
1.  **Sporadic:** Occurs randomly without a known cause or prior exposure.
2.  **Inherited (Familial):** Due to underlying genetic mutations that make the Prion Protein highly susceptible to spontaneous misfolding.
3.  **Transmitted:** Acquired through infection or direct exposure to contaminated tissues.

### Classification of Prion Diseases
The resulting clinical condition is broadly termed Transmissible Spongiform Encephalopathy (TSE). Below are the key specific diseases included under this umbrella:

| Disease Entity | Primary Host | Key Clinical and Pathological Features |
| :--- | :--- | :--- |
| **[[Creutzfeldt-Jakob disease]] (CJD)** | Humans | The most well-known human prion disease; causes rapidly progressive dementia and brain degeneration. |
| **Bovine Spongiform Encephalopathy (BSE)** | Cattle / Humans | Widely known as Mad-cow disease; can be transmitted to humans. |
| **Familial fatal insomnia** | Humans | An inherited form characterized by severe insomnia and an exaggerated startle response. |
| **Kuru** | Humans | A transmitted form historically associated with human populations practicing ritualistic cannibalism. |
| **Scrapie** | Sheep / Goats | The prototypical animal variant of the disease. |

*Data synthesized from sources.*

**Mnemonic to remember the major Prion Diseases:**
*Think of a farm gone wrong:* **"Crazy Mad Sheep Kill Families"**
*   **C** = **[[C**reutzfeldt-Jakob disease]]
*   **M** = **[[M**ad-cow disease]] (BSE)
*   **S** = **[[S**crapie]]
*   **K** = **[[K**uru]]
*   **F** = **[[F**amilial fatal insomnia]]

### Morphology and Histopathology
The defining morphologic hallmark of all Prion Diseases is the profound destruction of brain tissue without a classic inflammatory response. 
*   **Microscopic Appearance:** The characteristic finding is Spongiform change, which manifests as widespread vacuolations. 
*   **Cellular Damage:** The severe damage to Neurons and Glial cells is directly characterized by the formation of these intracellular vacuoles. 
*   This widespread vacuolization gives the brain parenchyma a distinct sponge-like appearance, which is the origin of the term Spongiform Encephalopathy.

> [!warning] Diagram Alert
> microscopic view showing severe spongiform change with characteristic intracellular vacuoles in the brain parenchyma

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
