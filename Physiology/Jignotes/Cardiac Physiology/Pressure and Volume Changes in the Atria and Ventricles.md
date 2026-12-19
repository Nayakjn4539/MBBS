---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 166
---

# Pressure and Volume Changes in the Atria and Ventricles

### Atrial Pressure Changes 
Changes in atrial pressure are most frequently studied clinically by evaluating the [[Jugular Venous Pulse]] (JVP), which acts as a direct manometer for right atrial pressure (Central Venous Pressure). The atrial pressure tracing typically exhibits three positive waves (a, c, and v) and two negative descents (x and y) during a single cardiac cycle.

#### Positive Waves
*   **'a' wave:** Produced by **atrial systole** (contraction). Blood is squeezed into the ventricles, causing a transient rise in atrial pressure. It coincides with the fourth heart sound (S4) and the PR interval of the electrocardiogram (ECG).
*   **'c' wave:** Produced during **isovolumetric ventricular contraction**. The sudden increase in ventricular pressure causes the closed atrioventricular valves (tricuspid/mitral) to bulge backward into the atria, creating a small pressure peak.
*   **'v' wave:** Produced by slow **venous return** filling the atria during ventricular systole while the AV valves are still closed. The pressure builds up until the AV valves open.

#### Negative Descents
*   **'x' descent:** Represents atrial relaxation and the downward displacement of the AV ring during ventricular systole.
*   **'y' descent:** Represents the rapid emptying of the atria into the ventricles immediately after the AV valves open.

#### Clinical Application of Atrial Pressure Waves
| Condition | JVP Abnormality | Physiological Basis |
| :--- | :--- | :--- |
| **[[Atrial Fibrillation]]** | Absent 'a' wave | Loss of coordinated atrial contraction. |
| **Complete Heart Block** | Cannon 'a' waves (Giant 'a' waves) | Atria contract against a closed tricuspid valve (AV dissociation). |
| **Tricuspid Stenosis / [[Pulmonary Stenosis]]** | Prominent 'a' wave | Atrium must contract with greater force against high resistance. |
| **Congestive Heart Failure** | Elevated mean Right Atrial Pressure | Accumulation of fluid/backward failure. |

---

### Ventricular Pressure Changes
Ventricular pressure fluctuates dramatically throughout the cardiac cycle to facilitate the unidirectional pumping of blood.

*   **Ventricular Diastole (Filling Phase):** Pressure in the ventricles drops to near zero (around 0-5 mmHg). As blood passively flows in from the atria, the pressure rises very slowly. During the final phase (atrial systole), a small pressure "bump" occurs.
*   **Isovolumetric Contraction:** Once the ventricles begin to contract, the AV valves close (1st heart sound). For a brief fraction of a second, all valves are closed. Ventricular pressure drastically and rapidly increases without any change in volume. 
*   **Rapid Ejection Phase:** When ventricular pressure exceeds aortic pressure (~80 mmHg for the left ventricle) and pulmonary artery pressure (~8 mmHg for the right ventricle), the semilunar valves open. Left ventricular pressure rises to a peak of **~120 mmHg**, and right ventricular pressure peaks at **~25 mmHg**.
*   **Isovolumetric Relaxation:** The ventricles begin to relax, and the semilunar valves close (2nd heart sound). Pressure drops precipitously back toward zero while all valves are closed, and volume remains constant. 

---

### Ventricular Volume Changes
The continuous filling and emptying of the ventricles define specific diagnostic volumes and capacities used to evaluate cardiac pump function. 

*   **End-Diastolic Volume (EDV):** The volume of blood in each ventricle at the end of diastole, just before contraction begins. 
    *   *Normal Value:* 110–130 mL.
*   **End-Systolic Volume (ESV):** The volume of blood remaining in each ventricle at the end of systole, after ejection is complete.
    *   *Normal Value:* 40–60 mL.
*   **Stroke Volume (SV):** The amount of blood ejected by each ventricle per beat. 
    *   *Formula:* SV = EDV - ESV
    *   *Normal Value:* 50–70 mL (or up to 90 mL in some textbook standards).
*   **Ejection Fraction (EF):** The percentage of the End-Diastolic Volume that is pumped out with each stroke. It is a critical index for assessing myocardial contractility and diagnosing [[heart failure]].
    *   *Formula:* EF = (SV / EDV) × 100 
    *   *Normal Value:* 50–65% (or 0.5–0.65). EF decreases significantly in systolic heart failure.

---

### The Pressure-Volume Loop of the Left Ventricle
The entire sequence of pressure and volume changes in the left ventricle can be plotted graphically as a single loop.

> [!warning] Diagram Alert
> Pressure-volume loop of the left ventricle showing the four phases of the cardiac cycle and the points of valve opening and closing

#### Phases of the Pressure-Volume Loop
1.  **Phase I (Period of Filling):**
    *   Starts with the opening of the mitral valve.
    *   Volume increases from the ESV (~50 mL) to the EDV (~120 mL).
    *   Pressure remains very low (rises slightly from ~2-3 mmHg up to ~5-7 mmHg).
2.  **Phase II (Isovolumetric Contraction):**
    *   Starts with the closure of the mitral valve.
    *   Volume remains fixed at the EDV.
    *   Pressure shoots up straight vertically from ~7 mmHg to ~80 mmHg.
3.  **Phase III (Period of Ejection):**
    *   Starts with the opening of the aortic valve (at ~80 mmHg).
    *   Volume decreases as blood is ejected (from 120 mL down to 50 mL).
    *   Pressure rises to a systolic peak of ~120 mmHg and then begins to fall.
4.  **Phase IV (Isovolumetric Relaxation):**
    *   Starts with the closure of the aortic valve.
    *   Volume remains fixed at the ESV.
    *   Pressure drops straight vertically from ~100 mmHg back down to near zero, completing the loop.

> [!warning] Diagram Alert
> Wiggers diagram showing pressure and volume changes, ECG, and phonocardiogram mapped on the same time scale during the cardiac cycle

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
