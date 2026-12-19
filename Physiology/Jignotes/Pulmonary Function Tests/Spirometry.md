---
status: pending
tags: []
subject: Physiology
topic: Pulmonary Function Tests
up: 597
---

# Spirometry

### Spirometry and Pulmonary Function Tests

**Spirometry** is the most commonly utilized, non-invasive clinical test among Pulmonary Function Tests (PFTs). It records the volume of air moved into and out of the lungs as a function of time, establishing the mechanical properties, baseline volumes, and dynamic flow rates of a patient's respiratory system. 

#### 1. The Spirometer
*   **Traditional Apparatus:** Consists of a hollow double-walled vessel filled with water to maintain an airtight seal. An inverted hollow cylindrical bell (typically 9 liters in capacity) sits within the water. As the patient breathes into a closed circuit, the bell rises and falls, moving a counterbalance and pen against a rotating kymograph drum (operating at speeds of 60 to 1200 mm/min) to trace a spirogram.
*   **Modern Apparatus:** Relies almost entirely on electronic, computerized spirometers utilizing pneumotachometers to measure instantaneous flow and integrate it into volume.

#### 2. Lung Volumes and [[Lung Capacities]] Measured
The spirometer effectively records the primary subdivisions of lung volume, aside from any measurement that involves the air permanently trapped in the lungs. 

*   **Tidal Volume (TV):** The volume of air inspired or expired with each quiet, normal breath. *Normal: ~500 mL*.
*   **Inspiratory Reserve Volume (IRV):** The maximal volume of air that can be inhaled forcibly *above* and beyond a normal tidal inspiration. *Normal: ~3000 mL*.
*   **Expiratory Reserve Volume (ERV):** The maximal volume of air that can be expelled by active expiratory effort *after* a normal passive tidal expiration. *Normal: ~1100 mL*.
*   **Vital Capacity (VC):** The maximum amount of air expired from fully inflated lungs. It is the sum of TV + IRV + ERV. *Normal: ~4600 mL*.
*   **Inspiratory Capacity (IC):** The maximum amount of air inspired from the resting end-expiratory level. It is the sum of TV + IRV. *Normal: ~3500 mL*.

**Limitations of Spirometry:**
Spirometry **cannot** measure any capacity that includes the **Residual Volume (RV)** (the air left in the lungs after maximal expiratory effort, *Normal: ~1300 mL*). 
Therefore, the following cannot be obtained via spirometry alone and require tests like the Helium dilution technique or Total body plethysmography:
1.  Residual Volume (RV)
2.  Functional Residual Capacity (FRC = RV + ERV)
3.  Total Lung Capacity (TLC = VC + RV)

> **Mnemonic for Unmeasurable Volumes:** 
> **"Refuse To Forget"** 
> Spirometry cannot measure **R**esidual volume, **T**otal lung capacity, or **F**unctional residual capacity.

#### 3. Dynamic Lung Volumes and Flow Rates
These parameters assess the patient's exhaled volume against time and provide crucial diagnostic data about airway patency.

*   **Forced Vital Capacity (FVC):** The patient inhales maximally to TLC, then exhales as rapidly, forcibly, and completely as possible to RV. *Normal: ~4600 mL*.
*   **Forced Expiratory Volume in 1 second (FEV1):** The volume of gas exhaled during the first second of the FVC maneuver. *Normal: > 80% of FVC*. 
*   **FEV1/FVC Ratio:** A critical diagnostic metric to evaluate airway obstruction. *Normal: 0.75 – 0.80*. 
*   **Maximum Mid-Expiratory Flow Rate (MMEFR) / FEF25-75%:** The average flow rate achieved during the middle third of the FVC maneuver. Highly sensitive for detecting the patency of small airways.
*   **[[Peak Expiratory Flow Rate]] (PEFR):** The highest instantaneous expiratory flow rate achieved during a forced exhalation. *Normal: 400 to 600 L/min*.
*   **Maximum Voluntary Ventilation (MVV):** The maximum volume of air a patient can breathe in and out in 1 minute with maximal effort. *Normal: 125 to 170 L/min*. 

#### 4. The Flow-Volume Loop
A dynamic graphical representation used extensively in modern clinics. 
*   **X-axis:** Lung volume.
*   **Y-axis:** Instantaneous flow rate.
*   **Methodology:** Expiratory flow rates are displayed *above* the horizontal line, and inspiratory flow rates are displayed *below* it. The maneuver plots a rapid ascent to PEFR, followed by a gradual decline in flow rate until Residual Volume is reached. Flow rates at specific points of remaining vital capacity (e.g., FEF50, FEF75) can be precisely calculated.

> [!warning] Diagram Alert
> A normal Flow-Volume Loop showing a rapid expiratory peak above the X-axis descending linearly to the Residual Volume, followed by a semi-circular inspiratory loop below the X-axis returning to Total Lung Capacity

#### 5. Clinical Application: Obstructive vs. Restrictive Patterns
Interpreting FEV1, FVC, and their ratio allows clinicians to distinguish between the two primary categories of pulmonary pathophysiology:

| Feature | Obstructive Pulmonary Disease | Restrictive Lung Disease |
| :--- | :--- | :--- |
| **Primary Defect** | Difficulty exhaling due to increased airway resistance | Difficulty expanding the lungs (parenchymal or chest wall stiffness) |
| **Examples** | [[Asthma]], Chronic Obstructive Pulmonary Disease (COPD), [[Bronchiolitis]], [[Cystic fibrosis]] | Pulmonary fibrosis, Scoliosis, Neuromuscular weakness |
| **Forced Vital Capacity (FVC)** | Normal or Decreased | **Significantly Decreased** |
| **FEV1** | **Significantly Decreased** | Decreased (proportionally to FVC) |
| **FEV1/FVC Ratio** | **Low (< 0.75)** | **Normal or Increased** |
| **Other Findings** | Decreased FEF25-75%, Elevated RV/FRC (air trapping) | Decreased TLC, decreased RV |

#### 6. Specialized Testing utilizing Spirometry
**Methacholine Challenge Test**
Utilized to diagnose airway hyperresponsiveness, a hallmark of Asthma. 
*   **Mechanism:** Baseline spirometry is recorded, followed by the inhalation of escalating concentrations of Methacholine (a synthetic muscarinic agonist).
*   **Diagnostic Threshold:** The test is halted when the FEV1 falls by 20% or more from baseline (known as the *Provocation Concentration 20* or **PC20**). 
*   **Interpretation:** A patient with asthma typically displays a PC20 at very low concentrations (< 8 mg/mL), indicating hyper-reactive airway smooth muscle.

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
