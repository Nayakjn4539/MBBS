---
status: pending
tags: []
subject: Physiology
topic: Pulmonary Function Tests
up: 598
---

# Forced Expiratory Volume

### Forced Expiratory Volume (FEV)

**Forced Expiratory Volume** (FEV), most commonly measured as **FEV1** (Forced Expiratory Volume in the first second), is a critical dynamic parameter assessed during **Pulmonary Function Tests** (PFTs) using **[[spirometry]]**. It measures the volume of air that can be forcefully exhaled in the first second following a maximal inspiration. 

#### Measurement Technique
1. The patient inhales maximally, filling the lungs to their **total lung capacity** (TLC).
2. The patient then exhales as rapidly, forcefully, and completely as possible down to their **residual volume** (RV).
3. The total volume of air exhaled during this entire maneuver is the **Forced Vital Capacity** (FVC).
4. The volume of air exhaled specifically during the *first second* of this maneuver is the **FEV1**.

> [!warning] Diagram Alert
> physiological spirogram showing lung volume changes over time with FEV1 and FVC clearly marked for normal, obstructive, and restrictive breathing patterns

#### The FEV1/FVC Ratio
The ratio of **FEV1** to **FVC** (expressed as a percentage) is the most important index used to differentiate between **[[obstructive lung diseases]]** and **[[restrictive lung diseases]]**.
*   **Normal Value:** In a healthy adult, the FEV1 is approximately 80% of the FVC (Normal range: >75% - 80%).

#### Clinical Interpretation & Pathophysiology

**1. Obstructive Lung Diseases**
*   *Pathophysiology:* Characterized by increased **[[airway resistance]]** due to narrowing of the airways, bronchospasm, or excessive mucus accumulation. Examples include **[[asthma]]**, **[[chronic bronchitis]]**, **[[emphysema]]**, and **chronic obstructive pulmonary disease** (COPD). This creates a severe limitation in expiratory airflow.
*   *PFT Findings:*
    *   **FVC** may be normal or slightly decreased.
    *   **FEV1** is markedly decreased because it takes much longer for the patient to push air out through the narrowed airways.
    *   **FEV1/FVC ratio** is significantly reduced (typically < 70% or 72%).

**2. Restrictive Lung Diseases**
*   *Pathophysiology:* Characterized by restricted lung expansion, decreased lung compliance (stiff lungs), or chest wall deformities. Examples include **pulmonary fibrosis**, **kyphoscoliosis**, and neuromuscular diseases like polio.
*   *PFT Findings:*
    *   **FVC** is markedly reduced due to the inability to fully expand and fill the lungs.
    *   **FEV1** is also reduced, but it decreases proportionally to the reduction in FVC.
    *   **FEV1/FVC ratio** remains normal or is even increased (supernormal, often >80%) because the increased elastic recoil of the stiff lungs causes them to empty rapidly.

#### Diagnostic Comparison

| Parameter | Normal | Obstructive Lung Diseases | Restrictive Lung Diseases |
| :--- | :--- | :--- | :--- |
| **FVC** | Normal | Normal or slightly ↓ | Markedly ↓ |
| **FEV1** | Normal | Markedly ↓ | ↓ (Proportional to FVC) |
| **FEV1/FVC ratio** | ~80% | **Decreased (<70%)** | **Normal or Increased (>80%)** |

#### Related Dynamic Lung Volumes Derived from the FVC Maneuver
*   **Maximum Mid-expiratory Flow Rate (MMEFR or FEF25-75%):** The maximum flow rate achieved during the middle half (25% to 75%) of the exhaled FVC. It is a highly sensitive and early indicator of patency and obstruction in small airways.
*   **[[Peak Expiratory Flow Rate]] (PEFR):** The absolute maximum rate of airflow achieved during forceful expiration. The normal value is 400–600 L/min. It indicates the general state of large airways and the overall strength of the respiratory muscles.

*Mnemonic for remembering the FEV1/FVC Ratio interpretation:*
*   **O**bstructive = **O**utflow problem (Ratio goes **DOWN** because air can't get out fast).
*   **R**estrictive = **R**estricted volume (Ratio stays **RIGHT** [normal or high] because air exits fast, but the total volume is restricted).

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
