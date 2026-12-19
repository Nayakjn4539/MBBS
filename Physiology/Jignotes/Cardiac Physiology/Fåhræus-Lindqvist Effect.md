---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 226
---

# FÃ¥hrÃ¦us-Lindqvist Effect

*(Please note: Detailed mechanics of the [[Fåhræus-Lindqvist Effect#FÃ¥hrÃ¦us-Lindqvist Effect|FÃ¥hrÃ¦us-Lindqvist effect]] are drawn from external medical knowledge and should be independently verified, although the foundational concepts of blood viscosity, plasma skimming, and hematological hindrance are derived from the provided texts.)*

### FÃ¥hrÃ¦us-Lindqvist Effect

#### Definition
The FÃ¥hrÃ¦us-Lindqvist effect is a major physiological phenomenon in hemodynamics where the apparent viscosity of [[blood]] decreases significantly as it flows through smaller [[blood vessels]]. This effect is most pronounced in vessels with a diameter between 10 and 300 micrometers, which primarily includes arterioles, venules, and larger capillaries within the microcirculation.

#### Mechanism of Action
The reduction in blood viscosity inside tiny tubes relies on the physical behavior of blood cells in a moving fluid column:
*   **Axial Accumulation:** As blood flows through a narrow blood vessel via [[laminar flow]], the red blood cells ([[Red Cells|erythrocytes]]) tend to migrate toward the central axis of the stream where the flow velocity is highest.
*   **Cell-Free Marginal Layer:** Because the erythrocytes concentrate in the center of the vessel, a layer of cell-free plasma forms adjacent to the [[Mechanisms maintining Fluidity of Blood|endothelial cells]] of the vessel wall. Since plasma has a much lower viscosity than whole blood, it acts as a lubricating layer, severely reducing wall friction and vascular resistance.
*   **Plasma Skimming:** When smaller blood vessels branch off from larger ones, they often draw fluid from the peripheral, cell-poor plasma layer. This results in a naturally lower hematocrit (tube hematocrit) in the microcirculation compared to the systemic circulation.

> [!warning] Diagram Alert
> Cross-sectional and longitudinal view of an arteriole showing axial accumulation of red blood cells in the center and the cell-free marginal plasma layer acting as a lubricant along the endothelial walls

#### Physiological Significance
*   **Reduction of Hematological Hindrance:** By decreasing the apparent viscosity of blood in the microcirculation, the total vascular resistance is significantly lowered. 
*   **Decreased Cardiac Workload:** Without this effect, the [[heart]] would need to generate an unsustainably high [[blood pressure]] to force heavily viscous blood through the narrow beds of the capillary circulation. This effect drastically decreases the cardiac workload and myocardial oxygen consumption.
*   **Optimal Tissue Perfusion:** It ensures steady and efficient blood flow, allowing for optimal exchange of oxygen, nutrients, and metabolic waste products between the capillaries and the [[Chemical acid-base buffer systems|interstitial fluid]].

#### Hemodynamic Comparison Based on Vessel Size

| Feature | Large Arteries (e.g., Aorta) | Microcirculation (e.g., Arterioles) |
| :--- | :--- | :--- |
| **Vessel Diameter** | Large (> 300 Âµm) | Small (10 - 300 Âµm) |
| **Apparent Viscosity** | Higher (constant) | Lower (due to FÃ¥hrÃ¦us-Lindqvist effect) |
| **Hematocrit Distribution** | Uniform throughout | Center-heavy (axial accumulation) |
| **Wall Friction** | Higher relative to plasma | Lowered by marginal plasma layer |
| **Plasma Skimming** | Minimal | Highly prevalent |

#### Related Hemodynamic Principles
*   **Poiseuille-Hagen formula:** This formula dictates that flow is inversely proportional to blood viscosity. The FÃ¥hrÃ¦us-Lindqvist effect acts as a physiological modifier to this rule, allowing for much greater flow in small vessels than the formula would initially predict for a constant viscosity.
*   **[[Reynolds Number]]:** Relates to the tendency for [[turbulent flow]] versus laminar flow. In the microcirculation, the Reynolds number is extremely low, ensuring highly laminar flow that facilitates the separation of red blood cells and plasma.

#### Mnemonic
To remember the core mechanism of the FÃ¥hrÃ¦us-Lindqvist Effect, think **F-L-E**:
*   **F**ast **L**ittle **E**rythrocytes
*(In the FÃ¥hrÃ¦us-Lindqvist Effect, the Erythrocytes group together and move Fast in the center axis, leaving the plasma behind on the edges to lubricate the vessel walls).*

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
