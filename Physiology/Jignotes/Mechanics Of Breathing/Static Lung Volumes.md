---
status: pending
tags: []
subject: Physiology
topic: Mechanics Of Breathing
up: 533
---

# Static Lung Volumes

### Overview of Static Lung Volumes
Static lung volumes refer to the volume of air in the lungs at various phases of the respiratory cycle, measured without respect to time. The mechanical properties of the lungs and the chest wall determine the ease with which these volumes can be changed. A standard spirometer is used to record these changes, producing a graphical tracing known as a spirogram. 

> [!warning] Diagram Alert
> spirogram tracing showing the 4 static lung volumes and 4 lung capacities

### The Four Basic Lung Volumes
The total amount of air the lungs can hold is subdivided into four primary, non-overlapping lung volumes.

*   **Tidal Volume (TV or VT):** The volume of air inspired or expired with each normal, quiet breath. It reflects the depth of resting breathing.
*   **Inspiratory Reserve Volume (IRV):** The extra volume of air that can be inspired with maximal effort over and above the normal tidal volume.
*   **Expiratory Reserve Volume (ERV):** The maximum extra volume of air that can be forcefully exhaled after the end of a normal tidal expiration.
*   **Residual Volume (RV):** The volume of air remaining in the lungs after a maximal, forceful exhalation. This volume cannot be exhaled, ensuring that the [[alveoli]] do not completely collapse. 

### The Four Lung Capacities
A lung capacity is a combination of two or more of the basic lung volumes. 

*   **Inspiratory Capacity (IC):** The maximum amount of air a person can inspire beginning at the normal resting expiratory level (IC = TV + IRV).
*   **Functional Residual Capacity (FRC):** The volume of air remaining in the lungs at the end of a normal passive exhalation (FRC = ERV + RV). 
    *   *Physiological Significance:* FRC represents the resting volume of the lungs where the inward elastic recoil of the lung parenchyma is exactly balanced by the outward recoil of the chest wall.
*   **Vital Capacity (VC):** The maximum amount of air a person can forcefully expire from the lungs after first filling them to their maximum extent (VC = TV + IRV + ERV).
*   **Total Lung Capacity (TLC):** The maximum volume to which the lungs can be expanded with the greatest possible inspiratory effort (TLC = VC + RV). 

> **Mnemonic for Lung Volumes & Capacities:**
> Volumes: **T**iny **I**nfants **E**njoy **R**esting (**T**V, **I**RV, **E**RV, **R**V)
> Capacities: **I** **F**ind **V**olumes **T**ricky (**I**C, **F**RC, **V**C, **T**LC)

### Measurement Techniques
While most volumes and capacities can be measured directly using [[spirometry]], any parameter that includes the Residual Volume cannot be measured this way. 

Because the lungs cannot be completely emptied, **RV**, **FRC**, and **TLC** must be measured indirectly using specialized techniques:
1.  **Helium dilution technique:** A closed-circuit method where the patient breathes a known concentration and volume of an inert gas (Helium). Applying the conservation of mass principle, the dilution of helium is used to calculate the unknown lung volume.
2.  **Body plethysmography:** The patient sits in an airtight box (body box) and pants against a closed mouthpiece. This method uses Boyle's Law ($P_1V_1 = P_2V_2$) to calculate the total volume of gas in the lungs.

*Clinical Note:* In healthy individuals, the FRC measured by helium dilution and body plethysmography are identical. In patients with obstructive lung disease (e.g., severe [[emphysema]]), premature airway closure causes air trapping. In these cases, plethysmography yields a much higher FRC because it measures all gas in the thorax, whereas helium dilution only measures gas that freely communicates with the airways.

### Normal Values in Healthy Adults
Values typically depend on age, sex, height, and weight. On average, lung volumes and capacities are 20% to 30% less in females compared to males, and are greater in large, athletic individuals. 

| Parameter | Formula / Components | Average Value (Adult Male) |
| :--- | :--- | :--- |
| **Tidal Volume (TV)** | N/A | ~500 mL |
| **Inspiratory Reserve Volume (IRV)** | N/A | ~3000 mL |
| **Expiratory Reserve Volume (ERV)** | N/A | ~1100 mL |
| **Residual Volume (RV)** | N/A | ~1200 - 1300 mL |
| **Inspiratory Capacity (IC)** | TV + IRV | ~3500 mL |
| **Functional Residual Capacity (FRC)** | ERV + RV | ~2300 - 2400 mL |
| **Vital Capacity (VC)** | TV + IRV + ERV | ~4600 mL |
| **Total Lung Capacity (TLC)** | VC + RV | ~5800 - 6000 mL |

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
