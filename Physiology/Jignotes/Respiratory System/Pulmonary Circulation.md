---
status: pending
tags: []
subject: Physiology
topic: Respiratory System
up: 525
---
# Pulmonary Circulation

### Anatomical Pathway of Pulmonary Circulation
The Pulmonary Circulation is a low-pressure, high-flow system that is responsible for carrying venous blood from the right side of the heart to the lungs for oxygenation and returning arterial blood to the left side of the heart.

1. **Right Ventricle** pumps deoxygenated blood into the **Pulmonary Trunk**.
2. Divides into the **Right and Left Pulmonary Arteries**.
3. Branches extensively to form a dense network of **Pulmonary Capillaries** that wrap around the alveoli.
4. Oxygenated blood is gathered into the **Right and Left Pulmonary Veins**.
5. Empties into the **Left Atrium**.

### Hemodynamics of the Pulmonary Circuit
The pulmonary vascular tree is highly distensible with thin walls, offering very low resistance to blood flow compared to the systemic circulation. This allows it to receive the entire **[[Cardiac Output]]** (approximately 5 L/min) without a massive increase in pressure.

*   **Pulmonary Artery Pressure**: 
    *   Systolic: ~25 mm Hg
    *   Diastolic: ~8 mm Hg
    *   Mean: ~15 mm Hg
*   **Pulmonary Capillary Pressure**: ~7 mm Hg. This exceptionally low pressure prevents excess fluid transudation, keeping the alveoli dry and preventing **Pulmonary Edema**.
*   **Left Atrial Pressure** (and Pulmonary Venous Pressure): ~2 mm Hg (ranges from 1 to 5 mm Hg). Clinically estimated by measuring the **Pulmonary Wedge Pressure**.

### Zonal Distribution of Pulmonary Blood Flow (West's Zones)
Due to the effects of gravity, pulmonary blood flow is unevenly distributed, varying significantly from the apex to the base of the upright lung. The lung is divided into three physiological zones based on the relationship between **[[Alveolar Pressure]] (PA)**, **Arterial Pressure (Pa)**, and **Venous Pressure (Pv)**.

> [!warning] Diagram Alert
> Zonal distribution of blood flow in the lungs showing Zones 1, 2, and 3 based on alveolar, arterial, and venous pressure gradients

*   **Zone 1 (Apex):** *PA > Pa > Pv*. 
    *   Capillaries are compressed by high alveolar pressure. 
    *   *Normal Physiology:* This zone is normally **absent** in healthy individuals. It only appears pathologically during severe hypotension (e.g., severe hemorrhage) or when alveolar pressure is artificially raised (e.g., positive-pressure mechanical ventilation).
*   **Zone 2 (Middle):** *Pa > PA > Pv*. 
    *   Blood flow is driven by the difference between arterial and alveolar pressure. 
    *   Flow is intermittent (peaks during systole when Pa is highest, falls during diastole). Often referred to as the "waterfall effect."
*   **Zone 3 (Base):** *Pa > Pv > PA*. 
    *   Blood flow is continuous and highest in this region because capillary pressures exceed alveolar pressure throughout the entire cardiac cycle.

### Regulation of Pulmonary Blood Flow
Unlike systemic vessels that dilate in response to hypoxia, the pulmonary vasculature actively constricts in response to low oxygen levels. 

#### Hypoxic Pulmonary Vasoconstriction (HPV)
*   **Mechanism:** Alveolar hypoxia decreases local blood flow. Hypoxia inhibits oxygen-sensitive **Potassium Channels** $\rightarrow$ K+ accumulates $\rightarrow$ membrane depolarization $\rightarrow$ opening of voltage-gated **Calcium Channels** $\rightarrow$ Ca2+ influx $\rightarrow$ smooth muscle contraction.
*   **Physiological Significance:** This serves as a vital homeostatic mechanism. It diverts (shunts) blood away from poorly ventilated (hypoxic) alveoli and redirects it to well-ventilated (normoxic) alveoli. This minimizes anatomical shunting and optimizes the **[[Ventilation-Perfusion Ratio]]** (V/Q ratio).

#### Neurohumoral Control
The autonomic resting tone in the pulmonary circulation is minimal, but the vessels respond strongly to various chemical and hormonal mediators.

| Pulmonary Vasoconstrictors | Pulmonary Vasodilators |
| :--- | :--- |
| Low PAO2 (**[[Hypoxia]]**) | High PAO2 |
| High PCO2 (**[[Hypercapnia]]**) | **[[Nitric Oxide]]** |
| **Thromboxane A2** | **[[Prostacyclin]]** |
| **[[Angiotensin\|Angiotensin II]]** | **[[Bradykinin]]** |
| **Endothelin** | **[[Acetylcholine]]** |
| **[[Serotonin]]** | **[[Dopamine Precursor - Levodopa\|Dopamine]]** |
| **[[Leukotrienes]]** | Beta-Adrenergic Catecholamines |

*Mnemonic for major Pulmonary Vasoconstrictors:* **HATE** $\rightarrow$ **H**ypoxia, **A**ngiotensin, **T**hromboxane A2, **E**ndothelin.

### Non-Respiratory Functions of Pulmonary Circulation
While Gas Exchange is the primary role, the vast surface area and location of the pulmonary capillary bed allow it to perform several critical secondary functions:
1. **Blood Reservoir**: The lungs contain ~450 mL of blood (about 9% of total blood volume). Due to high compliance, the lungs can serve as a reservoir. Upon assuming an upright posture or during hemorrhage, up to 300 mL of this blood can be shifted to the systemic circulation to sustain cardiac output.
2. **Filtration Mechanism**: The narrow pulmonary capillaries act as a physical sieve, trapping small venous thrombi, air bubbles, and fat emboli, preventing them from entering the systemic arterial circulation and causing catastrophic strokes or myocardial infarctions.
3. **Metabolic Functions**: The pulmonary endothelium is highly metabolically active. 
    *   It contains **Angiotensin-Converting Enzyme** (ACE), which converts inactive [[Angiotensin|Angiotensin I]] into the potent vasoconstrictor Angiotensin II.
    *   It inactivates/clears several vasoactive substances, such as Bradykinin, Serotonin, and certain [[Prostaglandins]].
4. **Fluid Balance**: The interplay of low hydrostatic pressure and high oncotic pressure prevents fluid accumulation, maintaining thin alveolar-capillary membranes for optimal diffusion.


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
