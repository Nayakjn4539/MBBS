---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 113
---

# Alveoli Histology

# Histology of Alveoli

[[Alveoli]] are thin-walled, polyhedral sacs that constitute the primary site of gaseous exchange in the lungs. The structural organization of the alveoli ensures a massive surface area optimized for the rapid diffusion of oxygen and carbon dioxide. 

> [!warning] Diagram Alert
> ultrastructure of the alveolar wall showing type 1 and type 2 pneumocytes, blood-air barrier, and capillary endothelium

### Cells of the Alveolar Epithelium
The alveolar epithelium is primarily composed of two highly specialized cell types, with a third minor cell type present in small numbers.

#### 1. Type I Pneumocytes (Squamous Alveolar Cells)
*   **Structure:** These are extremely thin, simple squamous cells that cover approximately 95% of the alveolar surface area. 
*   **Function:** They form the primary structural lining of the alveoli and are optimally designed for gas exchange.
*   **Key Features:** Adjacent cells are tightly connected to each other by occluding junctions. Type I pneumocytes are terminally differentiated and cannot undergo cell division.

#### 2. Type II Pneumocytes (Great Alveolar Cells / Septal Cells)
*   **Structure:** These are cuboidal or rounded cells with abundant cytoplasm that cover the remaining 5% of the alveolar surface area. 
*   **Function & Secretion:** They are responsible for producing [[pulmonary surfactant]], specifically dipalmitoylphosphatidylcholine (DPPC). This surfactant significantly reduces surface tension, preventing the alveoli from collapsing during expiration.
*   **Progenitor Role:** Type II pneumocytes act as the progenitor cells (stem cells) for Type I pneumocytes, regenerating the epithelial lining after lung injury.
*   **Electron Microscopy:** Under transmission electron microscopy (TEM), their apical cytoplasm features distinct lamellar bodies, which are stacks of membrane-bound granules containing the precursor to pulmonary surfactant.

#### 3. Brush Cells
*   Found in very small numbers within the alveolar epithelium. 
*   They act as sensory receptors to monitor the quality of the air entering the alveoli.

**Mnemonic to remember Pneumocytes:**
> **Type 1** is **1-layer thin** (squamous) to let the gas pass!
> **Type 2** is **2 bulky** (cuboidal) and creates **Surf-ac-2-ant** to repair and protect!

### Comparison of Alveolar Epithelial Cells

| Feature | Type I pneumocytes | Type II pneumocytes |
| :--- | :--- | :--- |
| **Shape** | Flattened / Squamous | Cuboidal / Rounded |
| **Surface Area Covered** | ~ 95% | ~ 5% |
| **Mitotic Ability** | Cannot divide | Capable of cell division (Progenitor cells) |
| **Primary Function** | Gaseous exchange | Production of pulmonary surfactant |
| **Key Ultrastructure** | Extensive thin cytoplasm | Prominent lamellar bodies (containing DPPC) |

### The Interalveolar Septum and Pores of Kohn
Adjacent alveoli share a common wall known as the interalveolar septum. 
*   **Components:** This septum contains a rich network of continuous, non-fenestrated pulmonary capillaries supported by a minimal amount of connective tissue. 
*   **Elasticity:** It is densely populated with elastic fibers, which are absolutely crucial for the elastic recoil of the lungs during expiration. 
*   **Pores of Kohn:** The septal walls are perforated by small openings called interalveolar pores or pores of Kohn. These pores allow the communication of air between adjacent alveoli, enabling collateral ventilation if a small airway becomes obstructed.

### The Blood-Air Barrier
The blood-air barrier is the microscopic membranous structure through which oxygen and carbon dioxide must diffuse. It consists of three tightly fused layers:
1.  **Alveolar Epithelium:** The ultra-thin cytoplasm of the Type I pneumocytes (coated with a thin film of surfactant).
2.  **Fused Basal Lamina:** The shared basement membrane of both the alveolar epithelial cell and the capillary endothelial cell.
3.  **Capillary Endothelium:** The cytoplasm of the continuous (non-fenestrated) endothelial cell of the pulmonary capillaries.

### Alveolar Macrophages (Dust Cells)
*   **Location & Origin:** Derived from circulating monocytes, alveolar macrophages freely roam the connective tissue septa and the alveolar lumen.
*   **Primary Function:** They serve as the first-line defense system of the lungs by clearing inhaled debris, pollen, and bacteria through phagocytosis.
*   **Dust Cells:** Due to their role in scavenging inhaled particulate matter (like carbon and tar in smokers), they are frequently referred to as dust cells.
*   **Heart Failure Cells:** In patients suffering from congestive heart failure, red blood cells can leak from engorged pulmonary capillaries into the alveolar spaces. The alveolar macrophages phagocytose these red blood cells and become laden with brick-red hemosiderin pigment. In this pathological state, they are clinically referred to as heart failure cells. 

### Clinical Correlates
*   **[[Neonatal Respiratory Distress Syndrome]] (Hyaline Membrane Disease):** A life-threatening condition in premature infants caused by a developmental insufficiency of pulmonary surfactant from immature Type II pneumocytes. This leads to high alveolar surface tension and massive alveolar collapse.
*   **Interstitial Lung Disease:** Conditions such as pulmonary eosinophilia result in the pathological thickening of the interalveolar septum via cellular infiltration, impairing gas diffusion.
*   **Bronchioalveolar Carcinoma:** A specific subtype of lung tumor where malignant cells characteristically grow along and line the pre-existing alveolar septa, preserving the underlying architecture.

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
