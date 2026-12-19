---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1511
---

### Hamilton's Dye Dilution Method

The **Hamilton's dye dilution method** is an application of the broader [[indicator dilution principle]] used primarily to measure [[cardiac output]]. It involves injecting a known quantity of a measurable dye into the venous circulation and monitoring its concentration in the arterial blood over time.

#### Principle of the Dye Dilution Method
The basic principle states that the output of the [[heart]] is equal to the amount of indicator injected divided by its average concentration in the arterial blood after a single circulation through the [[Omega-3 Fatty Acid#Cardiovascular System|cardiovascular system]]. 
*   **Formula:** 
    *   **Flow (F) = I / (c Ã— t)**
    *   **Cardiac Output (L/min)** = $\frac{\text{Amount of dye injected (mg)}}{\text{Mean concentration of dye (mg/L)} \times \text{Duration of the curve (sec)}} \times 60$
*   *Where:* 
    *   **I** = Total amount of dye injected
    *   **c** = Mean concentration of the dye during its first passage
    *   **t** = Duration of the first passage of the dye through the artery

#### Characteristics of an Ideal Dye
To yield accurate results without harming the patient or altering normal physiology, the dye or indicator used must meet specific criteria.

**Mnemonic to remember ideal dye properties: STAMP**
*   **S**tays in the compartment (does not leave the circulation easily)
*   **T**oxic-free (must be completely non-toxic to the body)
*   **A**ccurately and easily measurable
*   **M**ixes evenly throughout the [[Blood|blood plasma]]
*   **P**hysiologically inactive (must be unchanged by the body and should not affect cardiac output or heart function)

**Substances Commonly Used:**
*   Evans Blue (T-1824)
*   Indocyanine green
*   Coomassie blue

#### Procedure
1.  **Injection:** A known amount of the dye (e.g., 5 mg) is rapidly injected into a large systemic vein (like the basilic vein) or directly into the right atrium via a cardiac catheter.
2.  **Sampling:** The dye passes through the right ventricle, into the [[pulmonary circulation]], through the left heart, and into the systemic arterial system. 
3.  **Collection:** Serial blood samples are continuously collected from a peripheral artery (e.g., 1 sample every 2 seconds for about 45 seconds). 
4.  **Plotting:** The concentration of the dye in these samples is estimated and plotted against time on a graph.

#### The Time-Concentration Curve
*   **Primary Peak:** As the dye reaches the sampling artery, its concentration rises rapidly to a maximum and then begins to fall.
*   **Recirculation Peak:** Before the concentration falls completely to zero, the dye circulates back through the heart and lungs a second time, causing a secondary rise in the graph.
*   **Extrapolation:** To calculate the exact cardiac output from a *single* circulation, the early descending limb of the primary curve is extrapolated down to the zero point (usually on a semi-logarithmic scale) to eliminate the effects of the recirculating dye. The area under this newly extrapolated curve is used to calculate the mean dye concentration.

> [!warning] Diagram Alert
> A time-concentration curve showing the sharp primary rise in dye concentration, the descending limb, the secondary recirculation peak, and a dotted line demonstrating the extrapolation of the descending limb to the zero point on the x-axis.

#### Advantages and Disadvantages

| Advantages | Disadvantages |
| :--- | :--- |
| Highly accurate method for measuring cardiac output. | It is an invasive technique. |
| Directly measures the flow without requiring simultaneous measurement of oxygen consumption (unlike the Fick method). | Carries a risk of [[Hospital Infection Control\|infection]] and hemorrhage due to arterial and venous access. |
| | Cannot be repeated in quick succession; residual dye from a previous injection will cause errors in the concentration readings. |
| | The estimated cardiac output may be slightly higher than resting normal because the patient is conscious and the invasive procedure may cause apprehension. |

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
