---
status: pending
tags: []
subject: Physiology
topic: Mechanics Of Breathing
up: 539
---

# Flow-Volume Curve

### Definition and Overview
A Flow-Volume Curve (or Flow-Volume Loop) is a graphical representation used in clinical pulmonary function tests to evaluate the mechanics of breathing. It is created by continuously plotting the instantaneous flow rate of air against the lung volume during a forced maximal breathing maneuver. 

> [!warning] Diagram Alert
> A normal Flow-Volume Loop showing both the expiratory phase above the horizontal axis and the inspiratory phase below the axis, with key markers including PEFR, FVC, RV, and TLC

### Structure of the Curve
The loop consists of two distinct phases mapped on a coordinate system where the X-axis represents lung volume and the Y-axis represents airflow rate:
*   **Expiratory Flow-Volume Curve**: Displayed *above* the horizontal axis. It represents a maximal, forced exhalation starting from Total Lung Capacity (TLC) down to Residual Volume (RV). 
*   **Inspiratory Flow-Volume Curve**: Displayed *below* the horizontal axis. It represents a maximal, forced inhalation starting from Residual Volume (RV) back up to Total Lung Capacity (TLC).

### Key Parameters Measured
The Flow-Volume Curve allows for the direct measurement and calculation of several critical [[lung capacities]] and flow rates:
*   **Forced Vital Capacity (FVC)**: The total volume of air exhaled from full inspiration to full expiration.
*   **[[Peak Expiratory Flow Rate]] (PEFR)**: The highest maximum flow rate achieved during the forced expiratory maneuver.
*   **Forced Expiratory Flow at 50% (FEF50 or Vmax50%)**: The instantaneous flow rate at which exactly 50% of the FVC remains to be exhaled.
*   **Forced Expiratory Flow at 75% and 25% (FEF75 and FEF25)**: Flow rates recorded when 75% and 25% of the FVC remain, respectively.

### Physiological Principles of Airflow
The shape and limits of the Flow-Volume Curve are dictated by the physical properties of the [[Examination of the Newborn#Respiratory System|respiratory system]] during forced maneuvers:
*   **Effort-Dependent Region**: The early, ascending portion of the expiratory curve (from TLC up to the PEFR) is strictly dependent on the amount of muscular effort exerted by the patient. 
*   **Effort-Independent Region**: The descending limb of the expiratory curve (from PEFR down to RV) is completely independent of muscular effort. 
*   **Dynamic Airway Compression**: During the effort-independent phase, increasing expiratory effort raises pleural pressure, which subsequently compresses the airways. Flow limitation occurs at the Equal Pressure Point, where the pressure inside the airway equals the surrounding pleural pressure. This structural limitation prevents any further increase in the expiratory flow rate regardless of how hard the patient tries to exhale.

> **Mnemonic to remember effort regions**: 
> * **E**arly **E**xpiration **E**xpects **E**ffort (Peak flow depends on your push).
> * **L**ate **L**imits **L**ungs (Descending limb is limited by airway compression).

### Clinical Significance & Disease Patterns
Comparing a patient's Flow-Volume Loop against predicted normal values is an essential clinical tool for distinguishing between major types of lung disease.

#### 1. Obstructive Pulmonary Disease 
In conditions like [[Asthma]], [[Chronic Bronchitis]], and [[Emphysema]], there is an increased resistance to airflow due to airway inflammation, mucus accumulation, or loss of elastic recoil.
*   **Curve Shape**: The expiratory limb exhibits a characteristic "scooped-out" or concave appearance.
*   **Mechanism**: The Equal Pressure Point moves closer to the smaller, cartilage-devoid airways, causing premature airway closure. 
*   **Volume Shifts**: The curve is often shifted to the left (higher absolute lung volumes) due to air trapping, which manifests as an increased Residual Volume and Functional Residual Capacity.

#### 2. Restrictive Lung Disease
In conditions affecting lung expansion, such as Pulmonary Fibrosis or Chest Wall Deformities, the overall volume of the lung is restricted.
*   **Curve Shape**: The loop looks like a miniature version of a normal curve (often described as a "witch's hat"). The overall shape is preserved or slightly steeper.
*   **Volume Shifts**: The curve is shifted to the right, indicating a heavily decreased Total Lung Capacity and Vital Capacity.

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
