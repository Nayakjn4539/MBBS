---
status: pending
tags: []
subject: Pathology
topic: Hemodynamic Disorders
up: 85
---

# Systemic Thromboembolism

### Overview and Definition
Systemic Thromboembolism (or systemic arterial embolism) refers to the embolization of a solid intravascular massâ€”most commonly a Thromboembolusâ€”traveling through the systemic arterial circulation. Unlike venous emboli, which predominantly lodge in the pulmonary vasculature, systemic arterial emboli can travel to a wide variety of systemic capillary beds, ultimately occluding blood flow and leading to severe Tissue Infarction.

### Aetiology and Sources of Emboli
The vast majority of systemic emboli originate from the left side of the heart, with a smaller fraction arising from the arterial system or remaining idiopathic. 

*   **Intracardiac Origin (80% of cases):** Most systemic emboli arise from Intracardiac Mural Thrombi.
    *   **Left Ventricular Wall Infarcts:** Account for approximately two-thirds of cardiac-derived emboli. The damaged myocardium following a Myocardial Infarction promotes stasis and endothelial injury, leading to mural thrombosis.
    *   **Left Atrial Dilation and Fibrillation:** Account for approximately one-fourth of cardiac-derived emboli.
    *   **Other Cardiac Pathologies:** Include [[Rheumatic Heart Disease]], Cardiomyopathy, [[Infective Endocarditis]] (forming valvular vegetations), [[Congenital Heart Disease]], and Prosthetic Cardiac Valves.
*   **Arterial Origin:** The remainder of known sources include Aortic Aneurysms and ulcerated Atherosclerotic Plaques.
*   **Paradoxical Emboli:** Rarely, venous thrombi can pass through a right-to-left shunt (such as an atrial or ventricular septal defect) to bypass the lungs and enter the systemic circulation.
*   **Unknown Origin:** Approximately 10% to 15% of systemic emboli have an unidentified or ambiguous source.

**Mnemonic to remember the sources of Systemic Emboli:**
> **M A V A P**
> **M**yocardial Infarction (mural thrombi)
> **A**trial fibrillation/dilation
> **V**alvular vegetations (Infective Endocarditis, Rheumatic Heart Disease)
> **A**neurysms and **A**therosclerotic plaques
> **P**aradoxical emboli

> [!warning] Diagram Alert
> Flowchart depicting the origins of systemic emboli (80% cardiac, remaining from aorta/arteries or paradoxical) branching down to their common sites of lodgement

### Common Sites of Lodgement
Because systemic emboli travel via the arterial circulation, their resting point is determined by the source and the relative volume of blood flow directed to downstream tissues. 

| Site of Lodgement | Frequency | Clinical Significance |
| :--- | :--- | :--- |
| **Lower Extremities** | 75% | Most common site; typically presents as acute limb Ischaemia. |
| **Brain** | 10% | Travels via the carotid circulation; leads to strokes/Cerebral Infarction. |
| **Internal Visceral Organs** | 15% | Emboli may lodge in the Intestines (causing bowel infarction), Kidneys (causing wedge-shaped pale renal infarcts), [[Spleen]], or upper extremities. |

### Pathophysiology and Consequences
The clinical outcome and severity of Systemic Thromboembolism depend heavily on three critical factors:
1.  **Vulnerability to Hypoxia:** How sensitive the affected tissues are to Ischaemia (e.g., neurons in the brain are highly vulnerable compared to skeletal muscle).
2.  **Caliber of the Occluded Vessel:** The physical size of the artery blocked determines the extent of the territory compromised.
3.  **Presence of Collateral Circulation:** The existence of a dual or collateral blood supply dictates whether the tissue can survive the primary occlusion.

When these protective or compensatory mechanisms are insufficient, the definitive consequence of a systemic embolus is Tissue Infarction resulting in downstream organ necrosis.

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
