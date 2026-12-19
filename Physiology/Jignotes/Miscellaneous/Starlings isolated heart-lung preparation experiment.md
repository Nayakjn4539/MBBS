---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1514
---

# Starlings isolated heart-lung preparation experiment

### Isolated Heart-Lung Preparation

**Background and Discovery**
The isolated heart-lung preparation is a classic experimental model initially developed by Henry Newell Martin in 1881 and later famously utilized and refined by the English physiologist Ernest Henry Starling in the 1910s. This specific experimental setup was instrumental in revealing the intrinsic autoregulatory mechanisms of the [[heart]], culminating in the formulation of the Frank-Starling law of the heart.

**Purpose of the Experiment**
The primary objective of the preparation was to study the mechanical performance of the heart pumpâ€”specifically how it adapts to changes in preload ([[venous return]]) and afterload (aortic pressure)â€”completely independent of extrinsic neural and hormonal influences. 

> [!warning] Diagram Alert
> schematic representation of starling isolated heart lung preparation showing blood reservoir right atrium lungs and ascending aorta with hydraulic resistance

**Experimental Setup**
The procedure effectively isolates the cardiopulmonary circulation from the systemic circulation:
*   **The Preparation:** The heart and [[Anantomical development of lungs|lungs]] of an anesthetized animal (typically a dog) are isolated from the rest of the body's circulation.
*   **Venous Return Control:** A blood reservoir is connected via tubing to the right atrium. By altering the hydrostatic height of this reservoir, Starling could directly control and maintain the volume and pressure of blood returning to the heart, manipulating the preload.
*   **Arterial Pressure Control:** The ascending aorta is cannulated and connected to a hydraulic device with adjustable resistance. This allows precise control over the pressure against which the left ventricle must pump, manipulating the afterload.
*   **Oxygenation:** The lungs are preserved in the circuit and artificially ventilated to ensure continuous oxygenation of the circulating blood.

**Key Observations & Findings**

*1. Response to Changes in Preload (Constant Afterload)*
*   When the height of the venous reservoir was elevated, the ventricular filling pressure increased.
*   This progressive filling caused a corresponding increase in ventricular volume.
*   *Result:* The [[cardiac muscle]] stretched, leading to a more forceful contraction. At equilibrium, the stroke volume ejected by the ventricles increased to perfectly match the greater quantity of venous return.

*2. Response to Changes in Afterload (Constant Venous Return)*
*   When the hydraulic resistance in the aortic tubing was increased (mimicking elevated arterial pressure), the left ventricle initially struggled to overcome the counterforce, resulting in a temporarily diminished stroke volume.
*   Because venous return from the reservoir was held constant, blood temporarily accumulated in the ventricles during diastole.
*   *Result:* This internal accumulation caused a rise in ventricular diastolic volume and a physical increase in the length of the myocardial fibers. The increased fiber length generated a stronger contraction, which eventually enabled the left ventricle to pump a normal stroke volume against the elevated [[peripheral resistance]].

**The Frank-Starling Law of the Heart**
Based directly on the findings from the isolated heart-lung preparation, Starling (along with Otto Frank) established a fundamental principle of hemodynamics: 
> *Within physiological limits, the heart pumps all the blood that returns to it by the way of the veins, without allowing excessive damming of blood in the systemic circuit.*

*   **Underlying Mechanism:** The intrinsic ability of the heart to adapt to changing volumes of inflowing blood is driven by the length-tension relationship in cardiac muscle cells. Stretching the myocardial fibers increases the number of active cross-bridges between [[actin]] and [[myosin]] filaments, and increases the sensitivity of troponin C to [[calcium]], resulting in a more forceful contraction.

### Mnemonic to Remember the Frank-Starling Mechanism
**"More IN, More OUT"**
*   **I**ncreased filling (**N**ext beat)
*   **O**ptimizes myofilament overlap
*   **U**pgrades **T**ension

**Physiological & Clinical Implications**

| Concept | Implication in Human Physiology |
| :--- | :--- |
| **Ventricular Function Curve** | Demonstrates the direct relationship between end-diastolic volume and [[cardiac output]]. As filling pressure rises, stroke volume increases until a functional plateau is reached. |
| **[[Heart Failure]]** | In a failing heart, the Frank-Starling mechanism is compromised. The heart cannot adequately respond to increased preload, leading to venous pooling, [[Hemodynamic Pulmonary Edema\|pulmonary edema]], or peripheral edema. |
| **Exercise** | Increased venous return from the skeletal muscle pump acts to increase end-diastolic volume, natively triggering increased cardiac output to match the body's heightened metabolic demands. |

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
