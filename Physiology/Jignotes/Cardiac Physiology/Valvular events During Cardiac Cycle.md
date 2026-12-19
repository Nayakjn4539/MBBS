---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 167
---

# Valvular events During Cardiac Cycle

### Overview of Heart Valves

The human heart contains two main sets of valves that ensure the unidirectional flow of blood during the cardiac cycle. 

*   **Atrioventricular (A-V) valves**: Include the mitral valve (left) and tricuspid valve (right). They prevent the backflow of blood from the ventricles into the atria during ventricular systole. They close relatively softly and are structurally supported by chordae tendineae and papillary muscles, which prevent the valves from bulging back (everting) into the atria under high pressure.
*   **Semilunar valves**: Include the aortic valve (left) and pulmonary valve (right). They prevent the backflow of blood from the major arteries back into the ventricles during ventricular diastole. Because of the high pressures in the arteries at the end of systole, these valves snap closed forcefully. They have smaller openings than the A-V valves, resulting in higher ejection velocities and greater mechanical abrasion. They do *not* have chordae tendineae.

> [!warning] Diagram Alert
> anatomical cross-section of the heart demonstrating the location of the atrioventricular valves and semilunar valves with their respective chordae tendineae and papillary muscles

### Valvular Events in the Phases of the Cardiac Cycle

The sequential opening and closing of valves define the boundaries of the distinct mechanical phases of the cardiac cycle. 

#### 1. Ventricular Diastole (Filling Phases)
*   **Isovolumetric relaxation**: Immediately after ventricular ejection, ventricular pressure drops rapidly. The high pressure in the aorta and pulmonary artery forces the **semilunar valves to close**. The **A-V valves remain closed** because ventricular pressure is still higher than atrial pressure. No blood enters or leaves the ventricles.
*   **Rapid and Slow Ventricular Filling**: As ventricular pressure falls below atrial pressure, the **A-V valves open**. Blood rushes passively into the ventricles. The **semilunar valves remain closed**.
*   **Atrial systole**: The atria contract to squeeze the remaining 20% of blood into the ventricles. The **A-V valves remain open**, and the **semilunar valves are closed**.

#### 2. Ventricular Systole (Pumping Phases)
*   **Isovolumetric contraction**: As the ventricles begin to contract, ventricular pressure quickly exceeds atrial pressure, causing the **A-V valves to close**. The **semilunar valves remain closed** because the pressure has not yet exceeded arterial pressure. Volume remains constant while pressure spikes.
*   **Rapid and Reduced Ejection**: Once ventricular pressure surpasses aortic and pulmonary trunk pressures (around 80 mmHg for the left ventricle), the **semilunar valves open**. Blood is rapidly ejected into the circulation. The **A-V valves remain closed**, preventing regurgitation into the atria.

---

### Heart Sounds Associated with Valvular Events

Heart sounds are not produced by the actual opening of valves, but rather by the sudden closure of the vanes of the valves, which sets up vibrations in the surrounding fluids and cardiac walls.

*   **First heart sound (S1)**: 
    *   **Cause**: Closure of the A-V valves (mitral valve and tricuspid valve).
    *   **Timing**: Marks the onset of ventricular systole (specifically at the beginning of isovolumetric contraction).
    *   **Character**: Heard as a low-pitched, prolonged "LUB".
*   **Second heart sound (S2)**: 
    *   **Cause**: Closure of the semilunar valves (aortic valve and pulmonary valve).
    *   **Timing**: Marks the onset of ventricular diastole (specifically at the beginning of isovolumetric relaxation).
    *   **Character**: Heard as a short, sharp, and high-pitched "DUB".
*   **Third heart sound (S3)**: 
    *   **Cause**: Occurs during the rapid filling phase of ventricular diastole due to blood rushing into the ventricles. 
    *   **Significance**: Normal in children and young adults, but in older adults, it indicates an overloaded, dilated heart, such as in [[Heart failure|congestive heart failure]]. 
*   **Fourth heart sound (S4)**: 
    *   **Cause**: Coincides with atrial systole. It is caused by blood being forcefully pumped into a stiff, non-compliant ventricle. 
    *   **Significance**: An S4 is generally a pathological sign. When S3 and S4 are accentuated, it produces a [[Heart Sounds#Gallop Rhythm|gallop rhythm]].

> **Mnemonic for normal heart sounds:**
> Think **"A-V is Number 1"**: The **A-V** valves closing creates the **1**st heart sound. The remaining valves (Semilunars) create the 2nd heart sound.

---

### Applied Physiology: Cardiac Murmurs

Abnormal heart sounds produced during the cardiac cycle are known as cardiac murmurs. These are caused by valvular dysfunction resulting in turbulent blood flow. 

There are two main mechanisms of valvular defects:
1.  **Stenosis**: The valve orifice is narrowed and does not open completely. Blood flow is highly accelerated and turbulent as it is forced through the tight opening.
2.  **Regurgitation** (or Insufficiency): The valve is incompetent and does not close completely, allowing blood to flow backward.

The timing of a murmur (whether it is heard during systole or diastole) depends on which valve is diseased and the nature of the defect.

#### Timing of Heart Murmurs

| Valve Involved | Abnormality | Timing of Murmur |
| :--- | :--- | :--- |
| **Aortic or Pulmonary** | Stenosis | Systolic |
| **Aortic or Pulmonary** | Regurgitation | Diastolic |
| **Mitral or Tricuspid** | Stenosis | Diastolic |
| **Mitral or Tricuspid** | Regurgitation | Systolic |

*Note: The loudest murmur is often the high-pitched musical diastolic murmur produced by severe [[aortic regurgitation]], which can sometimes be heard several feet from the patient without a stethoscope.*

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
