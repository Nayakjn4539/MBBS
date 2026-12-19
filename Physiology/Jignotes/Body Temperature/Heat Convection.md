---
status: pending
tags: []
subject: Physiology
topic: Body Temperature
up: 786
---

# Heat Convection

### Mechanism of Heat Convection

*   **Definition:** Heat convection is the transfer of heat into or out of the body facilitated by the movement of molecules (such as a fluid or air) away from or toward the area of contact.
*   **Relationship to Conduction:** Convection acts as a major aid to [[heat conduction]]. Heat is initially conducted from the skin to the surrounding air or fluid, which then moves away to be replaced by new molecules.
*   **The Physics of Air Currents:** As the body heats the adjacent air, the specific gravity of the warmed air decreases. Because warm air rises and cool air falls, a continuous cycle is established where a new, cooler supply of air is constantly brought into contact with the body surface.
*   **Enhancing Factors:** The rate of convective heat transfer is dramatically increased if the object moves through the medium (e.g., a person swimming through water) or if the medium moves past the object (e.g., a fan blowing air through a room or wind blowing across the skin).

### Contribution to Overall Heat Balance

*   **Total Heat Loss:** Under resting conditions at an environmental temperature of 21°C, conduction and heat convection combined account for approximately **20%** of the body's total heat loss (equivalent to about 600 calories).
*   **Heat Gain:** Convection can also act to transfer heat *into* the body if the surrounding fluid or air is hotter than the body temperature. For example, when a body is immersed in warm or hot water, heat is rapidly convected and conducted into the tissues. 

| Mechanism of Heat Loss | Percentage of Total Loss (at 21°C) |
| :--- | :--- |
| Radiation | 50% |
| **Conduction and Heat convection** | **20%** |
| Evaporation from skin | 20% |
| Pulmonary loss | 7% |
| Loss in inspired air | 2% |
| Loss in feces and urine | 1% |

*[Note: Data adapted from the mechanisms of heat loss table]*

### Clinical and Applied Physiology

*   **Tolerance to Extreme Heat:** Convection is critical for survival in extreme temperatures. If the air is dry, sufficient convection air currents promote rapid evaporation from the skin. This convective assistance allows a person to withstand several hours of extreme environmental temperatures, up to 130°F.
*   **Protective Clothing and Heat Stress:** In environments with severe radiant heat (e.g., arid deserts), wearing loose white clothing is highly protective. The fabric screens against radiative hyperthermia, while its looseness permits the movement of air underneath the clothing, thereby maintaining essential heat dissipation through both heat convection and evaporation.

> [!warning] Diagram Alert
> Flowchart illustrating the cycle of warm air rising and cool air falling around a human body, demonstrating the continuous cycle of convective heat loss

### Mnemonic for Convective Heat Loss
Remember **F-A-C-T-S** to recall how convection works in the body:
*   **F**luid or Air movement is required.
*   **A**ids conduction.
*   **C**urrents increase the rate (e.g., wind or fans).
*   **T**wenty percent (20%) of resting heat loss (combined with conduction).
*   **S**pecific gravity changes (warm air rises, cool air falls).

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
