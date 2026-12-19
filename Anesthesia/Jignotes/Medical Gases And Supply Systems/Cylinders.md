---
status: pending
tags: []
subject: Anesthesia
topic: Medical Gases And Supply Systems
up: 46
---

# Cylinders

# Medical Gases And Supply Systems: Cylinders

### 1. Classification of Cylinders
Medical gas cylinders are fundamentally classified based on the physical state of the gas stored inside them. This is entirely dependent on the **Critical Temperature** of the gas, which is defined as the temperature above which a gas cannot be liquefied, no matter how much pressure is applied. 

*   **Non-Liquefiable (Compressed) Gases:** These gases have a critical temperature far below room temperature. Therefore, they cannot be compressed into a liquid at room temperature and are stored strictly as highly pressurized gases.
    *   *Examples:* Oxygen (O2) [Critical temp: -119 C], Medical Air [Critical temp: -140.6 C], Nitrogen (N2), Helium (He).
*   **Liquefiable Gases:** These gases have a critical temperature above room temperature. When high pressure is applied inside the cylinder, they easily compress into a liquid state. Thus, they exist in a dual phase: liquid at the bottom and vapor at the top.
    *   *Examples:* Nitrous Oxide (N2O) [Critical temp: 36.5 C], Carbon Dioxide (CO2), Cyclopropane.

### 2. Cylinder Build and Materials
The structural integrity of a cylinder is vital due to the immense pressure it holds.

*   **Molybdenum Steel Alloy:** The vast majority of medical gas cylinders are constructed from this alloy. It is favored because it is lightweight, highly resilient, and incredibly durable, allowing it to withstand high internal pressures safely. Some modern variants also contain a chromium alloy to further decrease weight.
*   **Aluminum:** Steel is highly ferromagnetic, making steel cylinders extremely dangerous in environments with strong magnetic fields. Therefore, for **MRI suites**, specialized aluminum cylinders are exclusively used to prevent the cylinders from becoming lethal projectiles.
*   **Safety Features Built into Cylinders:**
    *   **Wood's Metal Plug:** A fusible plug made of a low-melting-point alloy (bismuth, lead, tin, and cadmium) located on the cylinder yoke/valve. In the event of a fire, this plug melts before the cylinder's internal pressure reaches the explosive threshold (ruptures at roughly 3300 psig), safely venting the gas and preventing a ballistic explosion.
    *   **Bodok Seal:** A specialized neoprene washer bound by a metal ring, placed between the cylinder valve and the anesthesia machine yoke. It provides a gas-tight seal to prevent high-pressure gas leaks. 
    *   **Pin Index Safety System (PISS):** A mechanical safeguard preventing the accidental connection of the wrong gas cylinder to the anesthesia machine yoke. The cylinder valve has two specific holes that match two protruding pins on the machine yoke. 

**Mnemonic for Pin Index Safety System (PISS):**
*   **Air = 1, 5** (*A* is the **1**st letter, keeps you a**LIV**e)
*   **O2 = 2, 5** (*O-Two* has a **2**)
*   **N2O = 3, 5** (*N-2-O* has **3** characters)
*   **Entonox = 7** (*Lucky number 7 for painless labor*)

### 3. Cylinder Sizes and Capacities
Cylinders are sized alphabetically from **A to J** in order of increasing size and capacity. In the context of anesthesia and hospital supply, two sizes are predominantly utilized:

1.  **Size E (Emergency/Everyday):** These are the smaller, portable cylinders directly attached to the hanger yoke of the anesthesia machine to serve as a primary or backup gas supply. 
2.  **Size H (Huge/Hospital):** These are massive cylinders stored in central gas supply manifolds/banks that pipe gas directly into the operating room walls.

| Gas Type | Physical State in Cylinder | Size E Capacity (Liters) | Size E Pressure at 20 C (psig) |
|---|---|---|---|
| **Oxygen** | Gas | 625 - 700 (avg. 660 L) | ~ 2000 psi |
| **Medical Air** | Gas | 625 - 700 | ~ 2000 psi |
| **Nitrous Oxide** | Liquid & Gas | 1590 L | 745 - 760 psi |

### 4. Color Coding of Cylinders
Color coding is a crucial visual safety mechanism. Because standards differ geographically, it is vital to know both the International/Indian standards and the US standards.

| Gas | US Standard Color | International / Indian Standard Color |
|---|---|---|
| **Oxygen (O2)** | Green | Black body with **White** shoulders |
| **Nitrous Oxide (N2O)** | Blue | **Blue** body |
| **Medical Air** | Yellow | Grey body with **Black & White** shoulders |
| **Carbon Dioxide (CO2)** | Gray | **Grey** body |
| **Heliox** | Brown | Black body with **Brown & White** shoulders |
| **Entonox (50% O2 + 50% N2O)** | Blue & Green | Blue body with **White** shoulders |

**Mnemonic for Color Codes:**
*   **O**xygen: **O**reo cookie (Black body, White top) or Green (Trees give oxygen).
*   **N**itrous Oxide: Laughing gas makes you feel **Blue** (Sky high).
*   **A**ir: **A**ll colors mixed (Black & White shoulders on a Grey body) or Yellow (Sunlight).

### 5. Pressure Measurement and Content Estimation
The method for determining how much gas is left in a cylinder depends entirely on whether the gas is stored as a liquid or a gas. 

**Bourdon's Pressure Gauge:**
This is the standard gauge used to measure cylinder pressure. It contains a coiled, flexible metal tube that mechanically straightens out when exposed to high internal gas pressure. This straightening motion drives a gear mechanism that moves the indicator needle on the dial. 

**For Non-Liquefiable Gases (Oxygen, Air):**
*   **Rule:** The pressure inside the cylinder falls *directly in proportion* to the volume of gas remaining. It strictly follows Boyle's Law.
*   **Explanation:** If a full Oxygen E-cylinder reads 2000 psi and contains 660 Liters, a gauge reading of 1000 psi means the cylinder is exactly half full (330 Liters). 
*   **Clinical Application:** You can accurately calculate the remaining time before the cylinder is empty. (If you have 330 L left and your fresh gas flow is 3 L/min, you have exactly 110 minutes of oxygen left).

**For Liquefiable Gases (Nitrous Oxide):**
*   **Rule:** The pressure gauge is **COMPLETELY UNRELIABLE** for determining the remaining volume of gas until the cylinder is almost empty.
*   **Explanation:** Because N2O is stored as a liquid, as the N2O gas is consumed by the patient, the liquid at the bottom of the cylinder instantly vaporizes to replace the lost gas. This constant vaporization maintains a steady cylinder pressure of 745-760 psi. The pressure gauge will stubbornly read "Full" (760 psi) until every single drop of liquid has vaporized into gas. Once the pressure gauge finally begins to drop, only about 400 Liters (or 25% of the cylinder's capacity) remains. 
*   **Clinical Application:** The **ONLY** reliable way to determine how much Nitrous Oxide is left in a cylinder is to **weigh the cylinder** and subtract the "Tare Weight" (the empty weight of the cylinder, which is stamped on the metal shoulder).

**Filling Ratio (Filling Density):**
Because liquefiable gases expand significantly with temperature increases, cylinders containing them cannot be filled to the brim with liquid, or they would explode on a hot day. The Filling Ratio is the percentage of the weight of the gas placed in the cylinder compared to the weight of water the cylinder could hold. To prevent overfilling explosions, the filling ratio for N2O is strictly maintained at **68%** in temperate climates.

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
