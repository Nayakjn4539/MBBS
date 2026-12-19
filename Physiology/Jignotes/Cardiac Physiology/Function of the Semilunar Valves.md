---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 169
---

# Function of the Semilunar Valves

### Function and Physiology of the Semilunar Valves

The semilunar valves consist of the aortic valve and the pulmonary valve. They are crucial structures in cardiac physiology, ensuring the unidirectional, forward flow of blood from the ventricles into the great arteries while preventing backward flow (regurgitation) during ventricular relaxation.

#### Anatomical Structure and Integrity
*   **Composition:** The valve leaflets (or cusps) are composed of thin flaps of flexible, tough, endothelium-covered fibrous tissue. 
*   **Attachment:** They are firmly attached at their bases to the fibrous valve rings of the cardiac skeleton.
*   **Lack of Support Structures:** Unlike the atrioventricular valves (AV valves), the semilunar valves do *not* possess chordae tendineae or papillary muscles. 
*   **Durability:** Because they must withstand immense physical stresses, they are constructed with an especially strong, yet highly pliable, fibrous tissue matrix.

> [!warning] Diagram Alert
> Cross-sectional anatomical view of the heart comparing the structural attachments of the semilunar valves (lacking chordae tendineae) versus the atrioventricular valves

#### Hemodynamics and Valve Mechanics
The operation of the semilunar valves is entirely passive, dictated by the pressure gradients across them. 

1.  **Opening Mechanism:** During the rapid ejection phase of ventricular systole, when intraventricular pressure exceeds the pressure in the aorta or pulmonary trunk, the valves are forced open, allowing blood to be propelled into the systemic and pulmonary circulations.
2.  **High-Velocity Ejection:** Because the anatomical openings of the semilunar valves are significantly smaller than those of the AV valves, the velocity of blood ejection through them is much greater.
3.  **Closure Mechanism ("Snap" Closure):** At the end of ventricular systole, the ventricles begin to relax, dropping ventricular pressure. The high pressures maintained in the great arteries force blood backward toward the ventricles, catching the cusps and causing the semilunar valves to *snap closed* sharply.
4.  **Mechanical Abrasion:** Due to the combination of rapid, high-velocity ejection and the forceful "snapping" shut under high arterial pressure, the edges of the semilunar valves are subjected to significantly greater mechanical abrasion and wear-and-tear compared to the AV valves.

#### Role in the Cardiac Cycle and Heart Sounds
*   **Second Heart Sound (S2):** The abrupt closure of the aortic valve and pulmonary valve at the onset of isovolumetric relaxation produces a sudden pressure change. This causes the valve vanes and surrounding fluids to vibrate, generating the high-frequency second heart sound (S2), clinically heard as "dub".
*   **Valve Opening is Silent:** The opening of the semilunar valves is a relatively slow and smooth physiological process that normally produces no audible sound. 

#### Comparison of Cardiac Valves

| Feature | Semilunar Valves (Aortic/Pulmonary) | Atrioventricular Valves (Mitral/Tricuspid) |
| :--- | :--- | :--- |
| **Supporting Structures** | Lacks chordae tendineae & papillary muscles | Supported by chordae tendineae |
| **Closure Dynamics** | Snaps closed sharply under high arterial back-pressure | Softer, less forceful closure |
| **Blood Ejection Velocity** | Much greater (smaller valve orifice) | Much slower (larger valve orifice) |
| **Mechanical Stress** | High mechanical abrasion on leaflet edges | Lower mechanical abrasion |
| **Heart Sound Contribution**| Closure produces the second heart sound (S2) | Closure produces the first heart sound (S1) |

#### Clinical and Applied Physiology
*   **Valvular Stenosis:** A narrowed valve orifice that impedes blood flow, leading to accelerated and turbulent blood flow. This generates an abnormal cardiac murmur (e.g., a systolic murmur in [[aortic stenosis]]).
*   **Valvular Regurgitation (Incompetence):** Failure of the valve to close completely, allowing blood to flow backward during ventricular diastole. This produces a diastolic murmur.
*   **Disease Susceptibility:** Due to the high-pressure stresses acting upon the left side of the heart, the aortic valve is highly susceptible to degenerative damage. It is the second most frequently damaged valve (after the mitral valve) in [[rheumatic fever]], an autoimmune disease that creates hemorrhagic, fibrinous lesions on the inflamed valve edges.

*Mnemonic to remember the functional pairs of the heart valves:*
**"SPA"** = **S**emilunar valves are the **P**ulmonary and **A**ortic valves.
**"Try Pulling My Aorta"** = Order of blood flow through the valves: **Tri**cuspid, **Pul**monary, **Mi**tral, **Aort**ic.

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
