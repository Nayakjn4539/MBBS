---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 252
---

# Standard Bipolar Limb Leads

### Standard Bipolar Limb Leads (I, II, III)

Bipolar limb leads are electrocardiographic leads that record the potential difference between two electrodes placed on different sides of the heart, specifically on the limbs. Because the body fluids act as a good volume conductor, these leads capture the algebraic sum of the [[action potential]]s from the myocardium projected onto the frontal plane. 

#### Electrode Placement
In bipolar recordings, two exploring electrodes are placed on the body surface. The standard configuration uses the following attachment sites:
*   **Right arm (RA):** Used as an active electrode site.
*   **Left arm (LA):** Used as an active electrode site.
*   **Left leg (LL):** Used as an active electrode site (typically placed on the ankle).
*   **Right leg (RL):** Acts as a grounding electrode (or ground wire) to prevent external electrical interference during recording.

#### Polarity and Configuration of the Leads
By convention, the connections to the electrocardiograph dictate specific polarities for each lead to ensure that the QRS complex is upright in most normal individuals. An upward (positive) deflection is inscribed when the potential at the positive electrode exceeds the potential at the negative electrode.

*   **Lead I**: Records the potential difference between the right arm (negative) and the left arm (positive). Deflects upward when the left arm potential is greater than the right arm potential.
*   **Lead II**: Records the potential difference between the right arm (negative) and the left leg (positive). Deflects upward when the left leg potential is greater than the right arm potential.
*   **Lead III**: Records the potential difference between the left arm (negative) and the left leg (positive). Deflects upward when the left leg potential is greater than the left arm potential.

| Lead | Negative Electrode (−) | Positive Electrode (+) | Axis/Angle |
| :--- | :--- | :--- | :--- |
| **Lead I** | Right Arm (RA) | Left Arm (LA) | 0 degrees |
| **Lead II** | Right Arm (RA) | Left Leg (LL) | +60 degrees |
| **Lead III** | Left Arm (LA) | Left Leg (LL) | +120 degrees |

*Mnemonic to remember limb lead polarities*: **"RA is Really Awful (−), LL is Lovably Luminous (+)."** The Right Arm is *always* the negative pole, and the Left Leg is *always* the positive pole! The Left Arm swings both ways (Positive in Lead I, Negative in Lead III).

#### Einthoven's Triangle
The orientation of the three standard bipolar limb leads forms an equilateral triangle in the frontal plane, centered around the heart. 
*   The apices of this triangle are located at the right shoulder, left shoulder, and pubic region. 
*   Functionally, the arms and the left leg act as simple electrical extensions of these apices. 
*   The vector sum of all cardiac electrical activity inside this triangle at any moment represents the resultant cardiac vector.

> [!warning] Diagram Alert
> Einthoven's triangle superimposed on the human chest, indicating the positive and negative poles for standard limb leads I, II, and III

#### Axes and Vectorial Analysis
The bipolar limb leads help plot the mean QRS axis (or electrical axis of the heart) by analyzing the net deflections. Each lead forms a specific axis on the hexagonal reference system:
*   **Lead I Axis**: 0 degrees (runs exactly horizontally from right to left).
*   **Lead II Axis**: +60 degrees (runs from the upper right-hand corner to the lower left-hand corner).
*   **Lead III Axis**: +120 degrees.

When a cardiac vector points in the same direction as the axis of a given lead, it records a strong positive deflection. When it runs perpendicular to a lead's axis, it records a minimal or biphasic potential. 

#### Clinical Significance
*   **Diagnosing Conduction Blocks & Axis Deviations**: By comparing the QRS deflections across Leads I, II, and III, physicians can detect left axis deviation (axis < −30°) or right axis deviation (axis > +110°). These deviations can indicate ventricular hypertrophy or specialized conduction blocks like bundle branch block.
*   **Identifying Myocardial Infarction**: The standard limb leads help localize areas of infarction and cardiac muscle ischemia. For instance, inferior wall infarctions often show classic ST segment elevation and [[Q wave#Pathological Q Waves|pathological Q waves]] in Leads II and III, which look toward the bottom of the heart.
*   **Detecting [[Cardiac Arrhythmias]]**: Since bipolar limb leads provide a clear view of the timing of the cardiac cycle, they are universally utilized to diagnose rhythm abnormalities (e.g., [[atrial fibrillation]], [[tachycardia]], or [[bradycardia]]).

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
