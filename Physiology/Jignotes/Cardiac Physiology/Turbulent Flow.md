---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 224
---

# Turbulent Flow

### Definition and Characteristics of Turbulent Flow

Turbulent flow is an irregular, chaotic pattern of blood flow through the [[Omega-3 Fatty Acid#Cardiovascular System|cardiovascular system]] where fluid elements move irregularly in axial, radial, and circumferential directions. 

*   **Disruption of Streamlines:** Unlike [[laminar flow]] where blood moves in parallel, silent streamlines, turbulent flow disrupts this pattern, causing blood layers to mix.
*   **Formation of Vortices:** As blood flows chaotically, it generates localized circular currents known as vortices or eddy currents. 
*   **Energy Loss:** Because of the chaotic movement and high friction, turbulent flow dissipates significantly more kinetic energy than laminar flow, causing a greater drop in perfusion pressure along the vessel.

> [!warning] Diagram Alert
> visual comparison of laminar flow with parallel streamlines versus turbulent flow with chaotic eddy currents and vortices

### The Reynolds Number ($Re$)

The likelihood of blood transitioning from laminar flow to turbulent flow is predicted by a dimensionless mathematical value known as the [[Reynolds number]] ($Re$). 

**Formula:**
**$Re = \frac{\rho \cdot v \cdot D}{\eta}$**

| Variable | Definition | Effect on Turbulence |
| :--- | :--- | :--- |
| **$\rho$** | Density of the fluid | Directly proportional (constant in normal blood) |
| **$v$** | Velocity of blood flow | Directly proportional (**most important factor**) |
| **$D$** | Diameter of the blood vessel | Directly proportional |
| **$\eta$** | Viscosity of the fluid | Inversely proportional |

**Interpretation:** 
*   A rising Reynolds number indicates a higher tendency for turbulence. 
*   When $Re$ exceeds a critical threshold, the flow abruptly shifts from laminar to turbulent. 
*   **Mnemonic:** To remember what causes turbulence, think **"Fast, Wide, and Thin"** — Fast flow (high velocity), Wide vessels (large diameter), and Thin blood (low viscosity).

### Comparison: Laminar vs. Turbulent Flow

| Feature | Laminar Flow | Turbulent Flow |
| :--- | :--- | :--- |
| **Fluid Movement** | Straight, parallel streamlines | Chaotic, multi-directional |
| **Velocity Profile** | Parabolic (fastest in center, zero at edges) | Irregular |
| **Vortices** | Absent | Present (eddy currents) |
| **Acoustics** | Silent | Audible vibrations |
| **Energy Efficiency**| Highly efficient | Energy lost as heat and sound |
| **Thrombus Risk** | Low | High |

### Clinical Physiology and Applied Aspects

Turbulence generates audible vibrations and alters normal hemodynamics, forming the physiological basis for several crucial clinical findings.

#### 1. Generation of Auscultatory Sounds
*   **Murmurs:** When turbulent flow occurs within the chambers or valves of the [[heart]], it produces an audible sound known as a murmur.
    *   *Example:* In [[aortic stenosis]], blood is forced through a narrowed aortic valve during ventricular systole. This creates a "nozzle effect" with tremendous velocity, leading to severe turbulence in the aortic root and a harsh, loud systolic murmur.
*   **Bruits:** When turbulence occurs in a peripheral blood vessel (e.g., narrowed carotid artery), the resulting sound is termed a bruit. 
*   **[[Korotkoff Sounds]]:** The principle of turbulence is utilized to measure [[blood pressure]]. Inflating a sphygmomanometer cuff partially occludes the brachial artery. As blood spurts through the narrowed vessel segment during systole, it creates temporary turbulent flow, generating the audible Korotkoff sounds.

#### 2. Anemia and Functional Murmurs
*   In severe [[Definition and Classification of Anemia|anemia]], a patient suffers from a reduced hematocrit, which significantly decreases blood viscosity ($\eta$). 
*   Additionally, the body compensates for tissue hypoxia by increasing [[cardiac output]], which increases the velocity ($v$) of blood flow.
*   The combination of high velocity and low viscosity massively increases the Reynolds number, causing widespread turbulent flow. This manifests clinically as a **functional cardiac murmur** or flow murmur (a murmur not caused by structural valvular abnormalities).

#### 3. Increased Risk of Thrombosis
*   Blood clots (thrombi) are significantly more likely to form in areas of turbulent flow than in areas of laminar flow.
*   The chaotic vortices disrupt the protective layer of plasma near the vascular endothelium, allowing [[platelets]] and coagulation factors to interact with the vessel wall. 
*   *Clinical Context:* Patients with artificial heart valves or significant [[atherosclerosis]] develop local turbulence, putting them at high risk for thrombus formation and subsequent [[embolism]]. These patients often require anticoagulant therapy.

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
