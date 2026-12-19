---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1053
---

# Alzheimer's Disease

Alzheimer's disease is a progressive neurodegenerative disorder and represents the most common cause of [[Vascular Dementia|dementia]] in the elderly population. The incidence of the disease progressively increases with advancing age, typically presenting after the 5th decade of life. The disease process selectively targets the gray matter of the cerebral cortex, with prominent involvement of the parietal, frontal, and temporal lobes.

### Etiology and Pathogenesis

The exact etiology of Alzheimer's disease remains partially understood, but several key genetic and molecular mechanisms have been established:

*   **Amyloid Precursor Protein (APP) Processing:** The fundamental pathogenic event is the abnormal processing of amyloid precursor protein (APP), a transmembrane glycoprotein coded on chromosome 21. 
*   **Abnormal Cleavage:** Normally, APP undergoes alpha-cleavage. In Alzheimer's disease, it undergoes pathological beta-cleavage, resulting in the formation of toxic, insoluble Aβ amyloid (amyloid beta) peptides.
*   **Genetic Associations:** 
    *   Familial cases show a strong genetic predisposition.
    *   **[[Down syndrome]] ([[Chromosomal Abnormalities|Trisomy 21]]):** Patients with Down syndrome possess an extra copy of chromosome 21, leading to gene dosage effects and overexpression of the APP gene. This causes early-onset Alzheimer's disease in these individuals.
*   **Neurotransmitter Deficit:** There is a characteristic loss of cholinergic neurons within the nucleus basalis of Meynert, which correlates tightly with the severity of cognitive decline.

### Gross Pathology (Macroscopic Features)

The physical appearance of the brain undergoes significant structural changes due to widespread neuronal loss:
*   **Cerebral atrophy:** The brain is bilaterally atrophic and shows a prominent reduction in overall weight.
*   **Cortical Changes:** There is marked widening of the cerebral sulci and narrowing of the gyri.
*   **Ventricular Dilation:** Compensatory enlargement of the ventricles (hydrocephalus ex vacuo) secondary to the loss of brain parenchyma.

> [!warning] Diagram Alert
> Gross illustration of a normal brain hemisphere compared side-by-side with an Alzheimer's brain showing widened sulci, narrowed gyri, and dilated ventricles

### Microscopic Pathology (Histological Features)

The diagnosis of Alzheimer's disease is heavily reliant on identifying specific histopathological hallmarks in the brain tissue. These structures are optimally visualized using special stains such as the **Bielschowsky silver stain**.

| Pathological Feature | Cellular Location | Composition and Description |
| :--- | :--- | :--- |
| **Senile neuritic plaques** | Extracellular | Consist of a central core of Aβ amyloid surrounded by a halo of entangled, dystrophic neuritic processes. |
| **Neurofibrillary tangles (NFTs)** | Intracellular | Flame-shaped, filamentous collections of hyperphosphorylated tau protein. Normal tau protein is a microtubule-associated protein that stabilizes axons. |
| **Amyloid angiopathy** | Blood vessel walls | Deposition of Aβ amyloid within the walls of cerebral blood vessels. This weakens the vessels and significantly increases the risk of cerebral hemorrhage. |
| **Granulovacuolar degeneration** | Intracellular | Small intraneuronal cytoplasmic vacuoles that frequently contain dark, eosinophilic granules known as **Hirano bodies**. Hirano bodies are composed of [[actin]]. |

### Clinical Features

*   Progressive and irreversible dementia.
*   Initial presentation often involves insidious short-term memory loss.
*   Gradual deterioration of language, motor skills, and mood, eventually rendering the patient completely dependent on caregivers. 

> **Mnemonic for the Microscopic Hallmarks of Alzheimer's Disease:**
> Remember the word **PATH**:
> *   **P**laques (senile neuritic plaques containing Aβ amyloid)
> *   **A**ngiopathy (cerebral amyloid angiopathy)
> *   **T**angles (neurofibrillary tangles containing tau)
> *   **H**irano bodies (within areas of granulovacuolar degeneration)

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
