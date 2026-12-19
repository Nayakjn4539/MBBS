---
status: pending
tags: []
subject: Physiology
topic: Pulmonary Function Tests
up: 600
---

# Obstructive Lung Diseases

### Overview of Obstructive Lung Diseases

Obstructive lung disease is a category of respiratory disorders characterized by an impediment to airflow, particularly during expiration. The obstruction is typically caused by a combination of airway inflammation, smooth muscle constriction (bronchospasm), and increased mucus production. This structural compromise prevents the rapid and complete expulsion of air from the lungs, leading to characteristic changes in pulmonary function tests (PFTs).

### Common Etiologies
The major conditions classified under obstructive pulmonary disease can be remembered using a simple mnemonic.

> **Mnemonic: CBABE**
> *   **C** - [[Cystic fibrosis]] (a genetic defect in the CFTR channel causing highly viscous mucus)
> *   **B** - [[Bronchiectasis]]
> *   **A** - [[Asthma]] (characterized by reversible bronchospasm and airway hyperresponsiveness)
> *   **B** - Bronchitis (chronic, caused by an increase in mucus-secreting cells)
> *   **E** - [[Emphysema]] (destruction of alveolar walls and loss of elastic recoil)
> *(Note: Chronic bronchitis and emphysema are collectively grouped under Chronic Obstructive Pulmonary Disease or [[Chronic Bronchitis|COPD]]).*

### Pathophysiology of Airflow Limitation
During a forced exhalation, the driving pressure is the sum of the lung's elastic recoil pressure and the pleural pressure. 
*   In a diseased lung with airway inflammation and mucus, there is an abnormally high resistive drop in pressure along the airways.
*   This causes the equal pressure point to shift distally into the smaller airways (which are devoid of supporting cartilage).
*   Consequently, these small airways collapse during exhalation, a phenomenon known as premature airway closure.
*   This collapse causes air trapping, wherein the lungs fail to empty completely, leading to lung hyperinflation and diminished maximal expiratory flow rates.

### Findings on Pulmonary Function Tests (PFTs)

To diagnose and quantify the severity of obstructive lung disease, several dynamic and static lung volumes are measured using [[spirometry]] and helium dilution technique or body plethysmography.

| Parameter | Change | Physiological Basis |
| :--- | :--- | :--- |
| **Forced Expiratory Volume in 1 second (FEV1)** | Markedly Decreased | Increased [[airway resistance]] prevents air from being blown out rapidly in the first second. |
| **Forced Vital Capacity (FVC)** | Decreased or Normal | May be reduced due to air trapping limiting the total usable volume of the lung. |
| **FEV1/FVC ratio** | **Markedly Decreased** | **The hallmark of obstructive disease.** A ratio of less than 72% firmly indicates an airway obstruction. |
| **Total Lung Capacity (TLC)** | Increased | Air trapping causes the lungs to become hyperinflated. |
| **Residual Volume (RV)** | Markedly Increased | Premature airway closure prevents complete emptying, leaving a large volume of trapped air. |
| **Functional Residual Capacity (FRC)** | Increased | Represents the resting volume of the lungs, which rises as a direct result of gas trapping. |
| **Maximum Mid-expiratory Flow Rate (FEF25-75)** | Markedly Decreased | Also known as forced expiratory flow, this is a highly sensitive indicator of patency in the small airways. |

### Spirogram and Flow-Volume Loop Characteristics

*   **Physiological Spirogram:** When plotting exhaled volume against time, the curve is prolonged. The amount of air pushed out in the first second (FEV1) is noticeably low compared to the total air expired (FVC). 
*   **Flow-Volume Loop:** When instantaneous flow is plotted against volume, the maximal expiratory flow rates (such as the peak expiratory flow rate or PEFR) are diminished. The expiratory portion of the curve typically assumes a "scooped-out" or concave appearance, reflecting the premature collapse of smaller airways at lower lung volumes.

> [!warning] Diagram Alert
> flow-volume loop comparing a normal healthy subject to an obstructive lung disease patient, highlighting the concave expiratory limb and increased residual volume in obstruction

### Work of Breathing
Because of the significantly elevated airway resistance caused by mucus, bronchoconstriction, and inflammation, the [[work of breathing]] is greatly increased. To minimize the resistive work, patients with obstructive diseases often breathe at a higher lung volume (increased FRC), which helps to mechanically tether the airways open and increase airway caliber, offsetting the internal resistance.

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
