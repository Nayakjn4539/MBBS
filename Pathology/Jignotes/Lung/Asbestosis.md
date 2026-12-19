---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 526
---

# Asbestosis

### Definition and Overview
Asbestosis is a chronic occupational lung disease classified under [[pneumoconiosis]]. It is caused by the prolonged inhalation of asbestos dust (a family of crystalline hydrated silicates), leading to generalized interstitial pulmonary inflammation and progressive pulmonary fibrosis. 

### Etiology and High-Risk Occupations
Exposure typically occurs in occupational settings. High-risk individuals include:
*   Miners and millers of asbestos
*   Fabrication workers 
*   Construction workers
*   Shipping and shipyard workers 

### Types of Asbestos Fibres
Asbestos fibres exist in two distinct geometric forms that dictate their pathogenic potential:

| Feature | Serpentine Asbestos (Chrysotile) | Amphibole Asbestos |
| :--- | :--- | :--- |
| **Structure** | Curly and flexible fibres | Straight, stiff, and brittle fibres |
| **Prevalence** | Accounts for 90% of commercial asbestos | Less prevalent |
| **Pathogenicity** | Less pathogenic, more soluble | More rigid, less soluble, highly pathogenic |
| **Carcinogenicity**| Lower risk | Highly carcinogenic (especially for [[malignant mesothelioma]]) |

### Pathogenesis
Asbestos fibres are inhaled and readily reach the distal airways and alveoli due to their aerodynamic properties. 

> [!warning] Diagram Alert
> pathogenesis flowchart of asbestosis from inhalation of asbestos fibres to interstitial pulmonary inflammation and progressive fibrosis

1. **Inhalation and Deposition:** Fibres penetrate the respiratory bronchioles and alveolar ducts.
2. **Macrophage Interaction:** Alveolar macrophages attempt to phagocytose the inhaled fibres. 
3. **Cellular Injury:** The physical nature of the fibres damages the [[macrophages]], leading to incomplete phagocytosis and macrophage death.
4. **Release of Mediators:** Damaged and activated macrophages release fibrogenic cytokines, chemotactic factors, and oxygen-derived free radicals.
5. **Fibrogenesis:** These mediators stimulate continuous interstitial pulmonary inflammation, eventually resulting in widespread pulmonary fibrosis.

### Morphological Features
The diagnosis of asbestosis relies heavily on identifying characteristic gross and microscopic changes in the lung parenchyma and pleura.

#### Gross Pathology
*   **Lungs:** Firm, heavy, and reduced in volume with areas of interstitial fibrosis.
*   **Zonal Predilection:** Initially and most severely affects the **lower lobes** of the lungs.
*   **Honeycombing:** Advanced stages exhibit enlarged, thick-walled air spaces, referred to as honeycomb lung, prominent in the subpleural regions.
*   **Pleural Lesions:** 
    *   **Pleural plaques:** The most common and earliest lesions. These are circumscribed, flat, firm-to-hard, bilateral nodules (often calcified) found on the parietal pleura and the dome of the diaphragm. 
    *   **Visceral pleural fibrosis:** Dense fibrous thickening encasing the lung.

#### Microscopic Features
*   **Fibrosis:** Whorled collagen bundles and dense interstitial fibrosis with areas of [[emphysema]] between fibrotic regions.
*   **Asbestos Bodies (Ferruginous Bodies):** The histopathological hallmark of asbestosis. 
    *   *Appearance:* Golden-brown, beaded, dumbbell-shaped, or fusiform rod-like structures.
    *   *Composition:* An asbestos fibre core coated with iron and glycoprotein (secreted by macrophages).
    *   *Special Stain:* They stain intensely positive (blue) with the **Prussian blue stain** due to their iron content.

### Clinical Features
The disease has a slow, insidious onset, often manifesting 20 to 30 years after initial exposure.
*   Progressive dyspnoea (shortness of breath)
*   Dry or mildly productive cough
*   Hypoxemia and hypercapnia in late stages
*   Advanced cases progress to severe [[pulmonary hypertension]] and cor pulmonale (right-sided heart failure).

### Complications and Asbestos-Related Tumours
Prolonged exposure to asbestos dust can lead to both non-neoplastic and neoplastic pleural and pulmonary diseases.

| Category | Associated Conditions |
| :--- | :--- |
| **Non-Neoplastic Diseases** | Asbestosis (parenchymal fibrosis)<br>[[Pleural effusion]] (exudative)<br>Pleural plaques (most common overall lesion) |
| **Neoplastic Diseases** | **Bronchogenic carcinoma:** The *most common* malignancy associated with asbestos. *Note: The risk of lung cancer is synergistically increased (multiplying effect) if the worker also has a history of cigarette smoking.*<br><br>**Malignant mesothelioma:** The *most specific* tumour associated with asbestos exposure (can be pleural or peritoneal). *Note: Smoking does NOT increase the risk of mesothelioma.*<br><br>Laryngeal carcinoma |

> **Mnemonic for Asbestos-Related Complications:**
> Remember the **"A-B-C"** of Asbestos:
> **A** - **Asbestosis** (Interstitial fibrosis)
> **B** - **Bronchogenic carcinoma** (Most common cancer)
> **C** - **Cancer of the pleura** (Malignant mesothelioma - most specific cancer)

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
