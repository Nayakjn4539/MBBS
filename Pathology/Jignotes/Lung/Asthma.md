---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 519
---

# Asthma

### Definition
Asthma is an episodic, chronic inflammatory disorder of the airways characterized by increased responsiveness (hyperreactivity) of the [[tracheobronchial tree]] to a variety of stimuli. This results in widespread, spasmodic narrowing of the air passages (reversible bronchoconstriction), which may be relieved spontaneously or by therapy.

### Classification and Etiology
Clinically, asthma is classified into two major categories based on the triggering mechanisms, though many patients may exhibit mixed features.

| Feature | Extrinsic (Atopic/Allergic) Asthma | Intrinsic (Non-Atopic/Idiosyncratic) Asthma |
| :--- | :--- | :--- |
| **Onset** | Usually begins in childhood. | Often develops later in life (adulthood). |
| **Pathogenesis** | [[Type I hypersensitivity reaction]] mediated by [[IgE#Immunoglobulin E\|Immunoglobulin E]] (IgE). | Non-immune mechanisms; normal serum IgE levels. |
| **Triggers** | Environmental allergens (e.g., dust, pollen, animal dander, specific foods). | Respiratory tract infections (viruses), cold exposure, exercise, emotional stress, and certain drugs (e.g., aspirin-intolerant asthma). |
| **Family History** | Positive family history of allergic diseases (atopy) is common. | No significant family history of allergy. |

*Note: A third "Mixed type" exists where patients do not clearly fit into either category. Patients who develop asthma early in life have a strong allergic component, while those developing it later tend to be non-allergic.*

### Pathogenesis

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of bronchial asthma showing initial allergen exposure, IgE production, mast cell sensitization, and subsequent early and late phase responses

The pathogenesis involves complex immunological and genetic mechanisms, particularly prominent in atopic asthma:
1. **Genetic Predisposition:** The gene linked to atopy is located on Chromosome 5. There is also an association with ADAM33 (which encodes for matrix metalloproteinases).
2. **Initial Sensitization:** Exposure to an allergen stimulates the activation of TH2 cells, leading to the release of interleukins (IL-4, IL-5, IL-13).
3. **IgE Production:** These cytokines drive the production of Immunoglobulin E (IgE), which subsequently coats the surface of mast cells.
4. **Early-Phase Reaction:** Re-exposure to the antigen causes cross-linking of the bound IgE, triggering rapid mast cell degranulation. The release of mediators like histamine and leukotrienes induces immediate bronchospasm, increased vascular permeability, submucosal edema, and copious mucus production.
5. **Late-Phase Reaction:** An intense inflammatory cellular infiltrate follows, heavily dominated by [[Neutrophil Structure and Function|eosinophils]]. Eosinophils release major basic protein and galectin-10, which are highly toxic to the epithelial cells, perpetuating tissue damage and sustained bronchoconstriction.

### Morphologic Features
The pathologic evaluation of asthma is typically observed in autopsy specimens from patients dying of fatal attacks or from biopsy/sputum analysis. 

**Gross Pathology**
* The lungs are overdistended and hyperinflated due to air trapping.
* The bronchi and bronchioles are characteristically occluded by thick, viscid mucus plugs.

**Microscopic Pathology (Airway Remodeling)**
* **Epithelium:** The basement membrane of the bronchial epithelium is markedly thickened.
* **Submucosa:** Shows prominent edema and a dense inflammatory infiltrate consisting of [[lymphocytes]], plasma cells, mast cells, and notably, abundant eosinophils.
* **Glands & Muscle:** There is marked hypertrophy and hyperplasia of the submucosal glands as well as the bronchial wall smooth muscle.

#### Sputum and Mucus Plug Findings
> **Mnemonic for Asthma Sputum Findings:** Remember the **"3 Cs"** of Asthma!
> * **C**urschmann spirals
> * **C**harcot-Leyden crystals
> * **C**reola bodies

1. **Curschmann spirals:** Whorled, twisted strips of normal or degenerated shed respiratory epithelium trapped within the mucus plugs.
2. **Charcot-Leyden crystals:** Diamond-shaped, needle-like crystals composed of eosinophil membrane protein (galectin-10).
3. **Creola bodies:** Clumps or clusters of sloughed mucosal epithelial cells found in the sputum.

### Clinical Features
* Patients suffer from episodic acute exacerbations interspersed with asymptomatic periods.
* Characteristic clinical triad includes paroxysms of severe dyspnea, wheezing, and cough (often worse at night or early morning).
* Tightness and chest discomfort are notable during an attack.

### Complications
* **Status asthmaticus:** The most severe form of the disease. It is a continuous, unrelenting asthmatic attack that lasts for days to weeks. It is often unresponsive to routine therapy and can lead to severe cyanosis, hypoxia, and death.
* **Cor pulmonale:** Long-standing, chronic cases can develop right-sided heart failure due to prolonged pulmonary resistance.
* Recurrent superimposed pulmonary infections.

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
