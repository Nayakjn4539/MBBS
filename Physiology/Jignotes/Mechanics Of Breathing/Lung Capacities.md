---
status: pending
tags: []
subject: Physiology
topic: Mechanics Of Breathing
up: 534
---

# Lung Capacities

A lung capacity is formed by the summation of two or more fundamental lung volumes. These measurements are essential for evaluating the mechanical properties of the lungs and chest wall in both health and disease. 

Normal values for these capacities are typically based on an average healthy adult male, but they are generally 20% to 30% less in women and are larger in tall or athletic individuals.

> [!warning] Diagram Alert
> Spirogram plotting the four lung volumes and combining them into the four lung capacities over time

#### The Four Primary Lung Capacities

**1. Inspiratory Capacity (IC)**
*   **Definition:** The maximum amount of air that can be inspired following a normal, quiet expiration (from the end-expiratory level).
*   **Formula:** `IC = Tidal Volume (TV) + Inspiratory Reserve Volume (IRV)`.
*   **Normal Value:** ~2.5 to 3.5 Liters.

**2. Functional Residual Capacity (FRC)**
*   **Definition:** The volume of air remaining in the lungs at the end of a normal, quiet exhalation. It is also known as the resting volume of the lungs.
*   **Physiological Significance:** At FRC, the inward elastic recoil of the lung parenchyma is perfectly balanced by the outward elastic recoil of the chest wall; the transmural pressure across the respiratory system is zero.
*   **Formula:** `FRC = Expiratory Reserve Volume (ERV) + Residual Volume (RV)`.
*   **Normal Value:** ~2.4 to 2.5 Liters.

**3. Vital Capacity (VC)**
*   **Definition:** The maximum volume of air that can be forcefully and completely exhaled from the lungs after a maximal inspiration. 
*   **Formula:** `VC = Tidal Volume (TV) + Inspiratory Reserve Volume (IRV) + Expiratory Reserve Volume (ERV)`.
*   **Normal Value:** ~3.5 to 4.6 Liters.

**4. Total Lung Capacity (TLC)**
*   **Definition:** The total volume of air contained within the lungs at the end of a maximal, full inspiration. It represents the absolute maximum inflation the lungs can achieve.
*   **Formula:** `TLC = Vital Capacity (VC) + Residual Volume (RV)` or `TLC = TV + IRV + ERV + RV`.
*   **Normal Value:** ~5.0 to 6.0 Liters.

#### Measurement Techniques
*   **[[Spirometry]]:** Used to directly measure the Inspiratory Capacity and Vital Capacity.
*   **Indirect Methods:** Because Functional Residual Capacity and Total Lung Capacity both contain the Residual Volume (which cannot be exhaled), they **cannot** be measured by simple spirometry. Instead, they must be calculated using:
    *   **Helium dilution technique**
    *   **Total body plethysmography**

#### Clinical Significance
Alterations in lung capacities are the primary method for diagnosing and differentiating between major categories of pulmonary disease:
*   **[[Restrictive lung diseases]]** (e.g., pulmonary fibrosis, kyphoscoliosis): Characterized by a proportional decrease in all lung volumes, resulting in a significantly reduced Total Lung Capacity and Vital Capacity.
*   **[[Obstructive lung diseases]]** (e.g., [[emphysema]], [[asthma]], [[chronic bronchitis]]): Characterized by air trapping due to premature airway closure during expiration. This results in a markedly increased Functional Residual Capacity and Total Lung Capacity, while Vital Capacity may be normal or reduced.

#### Mnemonic for Lung Capacities
To remember which volumes make up which capacity, remember that **Capacities** are just **Combos** of volumes.
To remember the four capacities themselves:
**I** **F**ind **V**olumes **T**ricky!
*   **I** = **I**nspiratory Capacity
*   **F** = **F**unctional Residual Capacity
*   **V** = **V**ital Capacity
*   **T** = **T**otal Lung Capacity

#### Summary Table of Lung Capacities

| Lung Capacity | Volumes Combined | Description | Average Adult Male Value |
| :--- | :--- | :--- | :--- |
| **Inspiratory Capacity (IC)** | TV + IRV | Max air inspired after normal expiration | ~2.5 - 3.5 L |
| **Functional Residual Capacity (FRC)** | ERV + RV | Air left in lungs after normal expiration | ~2.4 - 2.5 L |
| **Vital Capacity (VC)** | TV + IRV + ERV | Max air expired after max inspiration | ~3.5 - 4.6 L |
| **Total Lung Capacity (TLC)** | VC + RV | Total air in lungs after max inspiration | ~5.0 - 6.0 L |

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
