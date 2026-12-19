---
status: pending
tags: []
subject: Pathology
topic: Environmental And Nutritional Diseases
up: 327
---

# Injury by Ionizing Radiations

### Mechanisms of Radiation Injury
*   **[[Radiation Carcinogenesis#Ionizing Radiation|Ionizing Radiation]]** is a significant cause of physical environmental injury, possessing sufficient energy to dislodge electrons from atoms and molecules.
*   **Types**:
    *   *Electromagnetic waves*: **[[Occupational Hazards|X-rays]]** and **Gamma rays**.
    *   *Particulate radiation*: **Alpha particles**, **Beta particles**, **Neutrons**, and **Protons**.
*   **Pathogenesis of Cellular Damage**:
    1.  **Direct Damage**: Radiation directly interacts with and damages **[[DNA]]**, leading to **chromosomal breakage**, translocations, or point mutations.
    2.  **Indirect Damage**: Radiation interacts with intracellular water (radiolysis) to generate highly reactive **[[Reactive Oxygen Species]] (ROS)** and **free radicals** (e.g., hydroxyl radicals), which secondarily damage DNA, lipids, and proteins.

> [!warning] Diagram Alert
> Flowchart showing the mechanisms of direct and indirect radiation injury at the cellular level

### Cellular Sensitivity to Radiation
The susceptibility of cells to radiation depends heavily on their mitotic activity. Rapidly dividing cells are the most vulnerable.
*   **Highly Sensitive**: **Hematopoietic cells** (in the **bone marrow**), **[[Lymphocytes]]**, **Germ cells** (in testes and ovaries), and **Gastrointestinal mucosal epithelium**.
*   **Moderately Sensitive**: **Endothelial cells**, **Fibroblasts**.
*   **Resistant**: Mature **Neurons**, **Skeletal muscle cells**, and **Bone**.

### Vascular and Connective Tissue Changes
*   Radiation predominantly affects the endothelial cells of small arteries and arterioles.
*   **Early changes**: Endothelial cell swelling, vacuolation, and necrosis.
*   **Late changes**: **Fibrointimal thickening**, thrombosis, and progressive **arteriolar sclerosis**. This vascular damage leads to chronic **ischaemic necrosis** and replacement of normal parenchymal cells by dense **fibrous tissue** (radiation fibrosis).

### Acute Radiation Syndromes (Total-Body Irradiation)
Exposure of large areas of the body to varying doses of radiation causes dose-dependent systemic effects, primarily affecting organ systems with high cell turnover.

| Dose | Primary Target System | Clinical Presentation | Time Course & Prognosis |
| :--- | :--- | :--- | :--- |
| **0 - 1 Sv** | None | Asymptomatic | Normal |
| **1 - 2 Sv** | **Hematopoietic System** (**Lymphocytes**) | **[[Neutropenia]]** and **[[lymphopenia]]** | 1 day to 1 week; Survival is excellent |
| **2 - 10 Sv** | **Bone Marrow** | Severe **[[leukopenia]]**, **[[haemorrhage]]**, **[[Alopecia Areata\|alopecia]]**, nausea, vomiting | 2 to 7 weeks; Variable mortality |
| **10 - 20 Sv** | **Small Bowel** | Severe nausea, vomiting, **[[diarrhoea]]**, and profound **electrolyte imbalance** | 5 to 15 days; 100% mortality |
| **> 50 Sv** | **[[Central Nervous System]]** | Nausea, vomiting, **ataxia**, **convulsions**, **[[coma]]** | 1 to 6 hours; 100% mortality |

### Localized and Organ-Specific Effects
*   **Skin**: 
    *   *Early*: **Erythema**, **[[edema]]**, desquamation.
    *   *Late*: **Dyspigmentation**, **skin atrophy**, and eventually skin cancers like **[[Squamous cell carcinoma]]** and **[[Basal cell carcinoma]]**.
*   **Lungs**: 
    *   *Early*: **[[Hemodynamic Pulmonary Edema|Pulmonary edema]]**, **[[Acute Respiratory Distress Syndrome]] (ARDS)**, **radiation pneumonitis**.
    *   *Late*: **Interstitial fibrosis**.
*   **[[Right-Sided Heart Failure#Gastrointestinal Tract|Gastrointestinal Tract]]**: Mucosal injury leading to **ulcers**, progressive fibrosis, **strictures**, and increased risk of cancer.
*   **[[Lymph nodes]] and [[Spleen]]**: Direct killing of lymphocytes leads to acute tissue loss, massive shrinkage, and eventual atrophy and fibrosis.
*   **Gonads**: Destruction of germ cells leading to **tubular atrophy** in testes and **stromal fibrosis** in ovaries, culminating in infertility.
*   **Central Nervous System**: Necrosis, **gliosis**, and development of CNS cancers; the adult brain is relatively resistant, but the embryonic brain is highly susceptible to the destruction of neurons and glial cells.

### Long-Term Consequences of Radiation
1. **[[Fibrosis]]**: Ischemic tissue damage from vascular sclerosis results in extensive scarring (e.g., radiation pneumonitis, GI strictures).
2. **[[Mutagenesis]] and Teratogenesis**: Incompletely or incorrectly repaired DNA damage in germ cells and embryonic tissue leads to mutations passed to progeny or severe birth defects.
3. **[[Radiation Carcinogenesis]]**: Radiation is a potent mutagen. Any dividing cell with a sustained mutation has the potential to undergo malignant transformation. 
    *   **Most frequent malignancies**: **Myeloid leukemias** (tumors of granulocytes/precursors).
    *   **Other high-risk tumors**: Cancers of the **thyroid** (especially in children and young adults), **[[breast cancer]]**, **lung cancer**, and **salivary gland tumors**.
    *   *Relatively resistant* to radiation-induced neoplasia: Skin, bone, and gastrointestinal tract (though they can still be transformed by sufficient doses of radiant energy).

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
