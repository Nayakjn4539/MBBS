---
status: pending
tags: []
subject: Physiology
topic: Pulmonary Function Tests
up: 601
---
# Restrictive Lung Diseases

### Restrictive Lung Diseases Overview

Restrictive Lung Diseases are a category of respiratory conditions characterized by a restriction in lung expansion, which results in a loss of lung volume. Unlike [[obstructive lung diseases]] (where airflow is impeded), patients with restrictive disorders typically have preserved expiratory flow rates relative to their reduced lung volumes.

In the context of Pulmonary Function Tests (PFTs), these diseases are primarily identified by a reduction in Forced Vital Capacity (FVC) and Total Lung Capacity (TLC), while maintaining a normal or even increased FEV1/FVC ratio. 

---

### Pulmonary Function Test (PFT) Findings

The hallmark of a restrictive pattern on a spirogram or [[flow-volume curve]] is the proportional decrease in dynamic lung volumes, contrasting sharply with the disproportionate drop in FEV1 seen in obstructive patterns.

*   **Total Lung Capacity (TLC):** Decreased
*   **Forced Vital Capacity (FVC):** Decreased
*   **Forced Expiratory Volume in 1 second (FEV1):** Decreased (proportionally to FVC)
*   **FEV1/FVC ratio:** Normal or Increased (≥ 0.80)
*   **Residual Volume (RV):** Variable (Decreased in parenchymal diseases; Normal or Elevated in specific extraparenchymal diseases)

> [!warning] Diagram Alert
> Flow-volume loop and physiological spirogram comparing a normal respiratory pattern to a restrictive lung disease pattern, highlighting the reduced FVC but steep/preserved expiratory flow rate

---

### Classification of Restrictive Lung Diseases

Restrictive lung diseases are broadly subdivided into two major pathophysiological categories based on the anatomical location of the defect: **Parenchymal Restrictive Disease** and **Extraparenchymal Restrictive Disease**.

#### 1. Parenchymal Restrictive Dysfunction
In these conditions, the restriction arises directly from damage, inflammation, or scarring within the lung tissue (lung parenchyma). 

**PFT Characteristics:**
*   **TLC:** Decreased
*   **RV:** Decreased
*   **VC:** Decreased
*   **FEV1/FVC ratio:** Normal or Increased

**Common Causes:**
*   **Pulmonary fibrosis:** Progressive scarring of the lung tissue.
*   **[[Pneumoconiosis]]:** Occupational lung diseases (e.g., [[Silicosis]], "black lung" disease from coal dust). *Pathophysiology:* Inhalation of particles like silica leads to phagocytosis by alveolar macrophages. The macrophages are unable to destroy the particles, die, and trigger a severe inflammatory response, leading to a granulomatous lesion with fibrosis.
*   **Radiation-induced interstitial lung disease:** Fibrosis resulting from targeted radiation therapy.

#### 2. Extraparenchymal Restrictive Dysfunction
These conditions restrict lung expansion due to external physical or neuromuscular limitations preventing the chest from expanding, despite the lung tissue itself often being entirely normal. It is further divided into two subcategories based on the phase of respiration affected:

**A. Inspiratory Dysfunction**
Occurs due to a stiff chest wall or isolated inspiratory muscle weakness. Adequate distending forces cannot be exerted on the lungs.
*   **TLC:** Reduced
*   **RV:** Normal (Not affected)
*   **Expiratory flow rates:** Preserved

**B. Inspiratory plus Expiratory Dysfunction**
Occurs due to generalized expiratory muscle weakness or a highly deformed chest wall that becomes abnormally rigid at lung volumes below the Functional Residual Capacity (FRC).
*   **TLC:** Reduced
*   **RV:** Significantly Elevated (Inability to forcefully expire down to a normal residual volume)
*   **FEV1/FVC ratio:** Can be altered depending on the exact strength of the expiratory muscles.

**Common Extraparenchymal Causes:**
| Category | Specific Conditions |
| :--- | :--- |
| **Neuromuscular diseases** | [[Myasthenia gravis]], Paralysis of diaphragm |
| **Chest wall diseases** | Kyphoscoliosis, [[Obesity]], [[Ankylosing spondylitis]] |

---

### Mechanics of Breathing in Restrictive Disease

Patients with restrictive lung diseases face specific mechanical challenges during the respiratory cycle, primarily due to changes in lung or chest wall distensibility.

*   **Decreased [[Lung Compliance]]:** The lungs become "stiff" and less easily distended. 
*   **Shifted Pressure-Volume Curve:** The static expiratory pressure-volume curve is shifted downward and to the right compared to a normal lung. Greater transpulmonary pressure is required to achieve the same change in lung volume.
*   **Increased [[Work of Breathing]]:** Because compliance is low, the amount of *elastic work* required to inflate the whole respiratory system is substantially increased. Patients expend significantly more energy to overcome the elastic recoil of the stiffened lungs or chest wall during inspiration.

> [!warning] Diagram Alert
> Static expiratory pressure-volume curves of the lungs demonstrating the downward and rightward shift seen in pulmonary fibrosis compared to a normal healthy lung, illustrating decreased compliance and increased work of breathing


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
