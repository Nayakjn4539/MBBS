---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 222
---

# Reynolds Number

## Definition and Formula
The Reynolds Number ($Re$) is a dimensionless physiological index used in Hemodynamics to predict whether blood flow will be [[Laminar flow|laminar]] or [[Turbulent flow|turbulent]].

The formula for calculating the Reynolds Number is:

$$Re = \frac{\rho \cdot v \cdot D}{\eta}$$

> [!warning] Diagram Alert
> formula of reynolds number showing the relation of variables to laminar and turbulent flow

### Determinants
| Variable | Description | Relationship to Reynolds Number |
| :--- | :--- | :--- |
| **$\rho$ (Rho)** | Density of the fluid (blood) | Directly proportional |
| **$v$ (Velocity)** | Blood flow velocity | Directly proportional |
| **$D$ (Diameter)** | Diameter of the blood vessel | Directly proportional |
| **$\eta$ (Eta)** | Blood viscosity | Inversely proportional |

*Mnemonic to remember the factors increasing turbulence: **"Thick Vessels Delay Viscosity"***
* **T**urbulence increases with:
* **V**elocity (Direct)
* **D**iameter (Direct)
* **D**ensity (Direct)
* Decreased **V**iscosity (Inverse)

---

## Clinical Significance: Laminar vs. Turbulent Flow

*   **Decreased Reynolds Number ($\downarrow Re$):** Favors **Laminar flow**. This is the normal, silent, and streamlined flow of blood within most blood vessels, where the fluid travels in parallel layers.
*   **Increased Reynolds Number ($\uparrow Re$):** Favors **Turbulent flow**. The flow becomes disorganized, chaotic, and creates eddy currents. This turbulence produces acoustic vibrations that can be heard clinically upon auscultation.

### Pathological Conditions Increasing Reynolds Number

The calculation of the Reynolds Number perfectly explains the hemodynamics behind clinically auscultated sounds:

1.  **[[Definition and Classification of Anemia|Anemia]]**
    *   **Mechanism:** Decrease in red blood cell mass leads to a significant drop in Blood viscosity ($\downarrow \eta$).
    *   **Result:** Because viscosity is in the denominator, a decrease in $\eta$ sharply increases $Re$.
    *   **Clinical Presentation:** Causes a hyperdynamic circulation and Turbulent flow, presenting clinically as a **Flow murmur** (or innocent Murmur) and venous hums.

2.  **Valvular Stenosis (e.g., [[Aortic Stenosis]])**
    *   **Mechanism:** Blood is forced through a narrowed valve orifice. To maintain constant flow ($Q = A \cdot v$), the Blood flow velocity ($v$) must increase dramatically across the narrowing ($\uparrow v$).
    *   **Result:** Since velocity is directly proportional to $Re$ (in the numerator), the extreme rise in velocity overcomes the drop in diameter, causing a massive increase in $Re$.
    *   **Clinical Presentation:** Leads to extreme Turbulent flow presenting as a loud, harsh pathological **Heart murmur**.

3.  **Vessel Narrowing / [[Atherosclerosis]]**
    *   **Mechanism:** Atherosclerotic plaques narrow the vessel, sharply increasing the Velocity ($v$) of the blood at the localized site.
    *   **Result:** The high velocity increases the Reynolds Number.
    *   **Clinical Presentation:** Creates a localized **Bruit** that can be auscultated over the affected vessel (e.g., Carotid bruit).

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
