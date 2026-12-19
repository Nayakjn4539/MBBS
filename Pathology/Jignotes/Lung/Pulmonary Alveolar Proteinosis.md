---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 530
---


# Pulmonary Alveolar Proteinosis (PAP)

Pulmonary Alveolar Proteinosis (PAP) is a rare respiratory disorder characterized by the abnormal accumulation of physiological substances within the pulmonary parenchyma. Fundamentally, PAP results from a fundamental defect in pulmonary macrophage function. This functional impairment results in the ineffective clearance and impaired removal of [[Pulmonary Surfactant|surfactant]] from the alveolar spaces and bronchiolar spaces, leading to its toxic accumulation. 

*(Note: The following detailed sections regarding the classification, morphology, clinical features, and diagnosis of PAP contain supplementary medical information that goes beyond the provided sources to offer a complete understanding of the disease. Please independently verify this external information.)*

### Etiology and Classification

The primary driver of the disease is the failure of the pulmonary macrophage to degrade and clear surfactant components. Based on the underlying cause of this macrophage dysfunction, PAP is classified into three main distinct categories:

| **Classification** | **Description & Pathogenesis** | **Epidemiology** |
| :--- | :--- | :--- |
| **Autoimmune (Primary) PAP** | Caused by neutralizing autoantibodies against GM-CSF (Granulocyte-Macrophage Colony-Stimulating Factor). Without GM-CSF signaling, macrophages cannot mature or properly catabolize surfactant. | Accounts for ~90% of cases. Typically seen in adults (30–50 years). |
| **Secondary PAP** | Occurs secondary to underlying conditions that impair macrophage function or numbers, such as hematologic malignancies (e.g., leukemia), immunodeficiency, or toxic inhalation (e.g., severe silica dust exposure). | Less common. Usually resolves if the underlying condition is successfully treated. |
| **Congenital/Genetic PAP** | Results from genetic mutations in surfactant proteins (e.g., *SFTPB*, *SFTPC*, *ABCA3*) or GM-CSF receptor genes (*CSF2RA*, *CSF2RB*). | Extremely rare. Typically presents in neonates or young children with severe respiratory failure. |

> [!warning] Diagram Alert
> Pathogenesis of Pulmonary Alveolar Proteinosis showing GM-CSF dysfunction leading to impaired macrophage clearance and subsequent surfactant accumulation in alveoli

### Morphological Features

The pathological hallmarks of Pulmonary Alveolar Proteinosis are striking and highly characteristic on both gross and microscopic examination.

**Gross Pathology:**
*   Lungs are typically heavy, voluminous, and solid.
*   Cut surfaces exude a turbid, milky, or yellow-white fluid (representing the accumulated surfactant and lipid-rich material).

**Microscopic Pathology:**
*   The alveolar spaces are distended and filled with a dense, granular, eosinophilic (pink-staining) lipoproteinaceous exudate. 
*   **Staining:** The intra-alveolar material is strongly positive for Periodic acid-Schiff (PAS) stain and is diastase-resistant.
*   **Cellular features:** The exudate often contains cholesterol clefts and necrotic ghosts of lipid-laden macrophages.
*   **Alveolar walls:** Characteristically, the alveolar septa and interstitial spaces remain relatively normal and intact, without significant fibrosis or prominent inflammatory cell infiltration.

### Clinical Features

The clinical presentation is typically insidious and progressive:
*   Progressive exertional [[Common Respiratory symptoms#Dyspnea|dyspnea]] (shortness of breath).
*   Productive cough, often described as yielding chunky, gelatinous, or milky sputum.
*   Fatigue, low-grade fever, and weight loss.
*   Risk of secondary opportunistic infections (e.g., *Nocardia*, fungi) due to defective pulmonary macrophage function.

### Diagnostic Evaluation

*   **Radiology (HRCT):** High-Resolution Computed Tomography classically shows bilateral, patchy, ground-glass opacifications superimposed on thickened interlobular septa, creating a distinctive **crazy-paving pattern**.
*   **Bronchoalveolar lavage (BAL):** Yields a characteristic opaque, milky-white fluid. Cytology shows PAS-positive lipoproteinaceous material and sparse, engorged macrophages.
*   **Biopsy:** Transbronchial or open lung biopsy confirms the microscopic features described above.
*   **Serology:** Testing for anti-GM-CSF antibodies is highly sensitive and specific for the autoimmune variant.

### Treatment and Management

*   **Whole-lung lavage (WLL):** The historical gold standard for symptomatic patients. It physically washes out the accumulated surfactant using liters of warm saline under general anesthesia.
*   **GM-CSF Therapy:** Subcutaneous or inhaled GM-CSF replacement therapy is increasingly used for the autoimmune variant to bypass the autoantibodies and stimulate macrophage maturation.

### Mnemonic for Quick Recall
To remember the key features of PAP, remember the acronym **PAP**:
*   **P** - **P**AS-positive, **P**roteinaceous exudate 
*   **A** - **A**lveolar macrophage defect (cannot clear surfactant)
*   **P** - **P**aving pattern on CT scan ("Crazy-paving")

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
