---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 161
---

### The Atrial Cycle

The atrial cycle is an essential component of the overall cardiac cycle, focusing on the rhythmic contraction (systole) and relaxation (diastole) of the atria. The primary role of the atria is to act as **primer pumps** for the ventricles, ensuring adequate ventricular filling before the main contractile force of the heart propels blood into the systemic and pulmonary circulations. 

#### 1. Primer Pump Function of the Atria
Blood continuously flows from the great veins (superior and inferior vena cava, and pulmonary veins) into the atria. 
*   **Passive Filling:** Approximately 80% of the blood flows directly through the atria into the ventricles even before the atria contract.
*   **Active Filling (Primer Pump):** Atrial contraction usually causes an additional 20% filling of the ventricles. Therefore, the atria function as primer pumps that increase the ventricular pumping effectiveness by about 20%.
*   **Functional Reserve:** The heart can continue to operate under most resting conditions even without this extra 20% effectiveness (e.g., in [[atrial fibrillation]]). However, during exercise or [[tachycardia]] when diastolic filling time is drastically reduced, this atrial contribution becomes highly critical to maintain [[cardiac output]].

#### 2. Phases of the Atrial Cycle

**A. Atrial Systole**
*   Occurs during the last phase of ventricular diastole (specifically, the last rapid filling phase).
*   Initiated by the spontaneous generation of an action potential in the sinoatrial node (SA node), leading to atrial depolarization.
*   Right and left atria contract almost simultaneously, forcing the remaining 20% of blood volume into the ventricles.
*   Corresponds to a rise in intra-atrial pressure: normal right atrial pressure rises 4 to 6 mmHg, and left atrial pressure rises about 7 to 8 mmHg.

**B. Atrial Diastole**
*   Following contraction, the atria undergo a prolonged period of relaxation.
*   During this phase, the atrioventricular valves (tricuspid and mitral valves) are closed due to high pressure in the contracting ventricles.
*   The atria act as a continuous reservoir, passively filling with venous return from the lungs and systemic circulation. 

#### 3. Atrial Pressure Changes (The Jugular Venous Pulse)
The pressure changes within the right atrium are transmitted back into the large veins and can be recorded as the [[jugular venous pulse]] (JVP). The atrial pressure curve exhibits three distinct positive elevations and two negative descents during the cardiac cycle:

| Wave/Descent | Phase of Cardiac Cycle | Physiological Cause |
| :--- | :--- | :--- |
| **a wave** | Atrial systole | Right atrial contraction forces blood into the ventricle. |
| **c wave** | Isovolumetric Ventricular Contraction | Bulging of the tricuspid valve backward into the right atrium due to increasing ventricular pressure. Also partially caused by the transmitted pulsation from the adjacent carotid artery. |
| **x descent** | Atrial diastole | Atrial relaxation and downward displacement of the tricuspid valve during ventricular ejection. |
| **v wave** | Late Ventricular Systole | Slow accumulation of venous blood in the atria against a closed tricuspid valve. |
| **y descent** | Early Ventricular Diastole | Opening of the tricuspid valve and rapid emptying of atrial blood into the ventricle. |

> **Mnemonic for Atrial Pressure Waves:**
> **A**tria contract (**a** wave)
> **C**usps bulge (**c** wave)
> **V**eins fill against a closed valve (**v** wave)

> [!warning] Diagram Alert
> Atrial pressure curve showing a, c, and v waves superimposed on the corresponding ECG and ventricular pressure curves

#### 4. Electrical and Heart Sound Correlations
*   **Electrical Events (Electrocardiogram):**
    *   **[[P wave]]:** Represents atrial depolarization. It immediately precedes atrial systole.
    *   **Atrial Repolarization (Ta wave):** Ordinarily obscured on the ECG because it occurs simultaneously with the much larger QRS complex (ventricular depolarization).
    *   **PR Interval:** Represents the physiological delay of conduction through the atrioventricular node (AV node), allowing the atria to finish contracting before ventricular systole begins.
*   **Heart Sounds:**
    *   **Fourth heart sound (S4):** Normally not heard in healthy adults. It is produced by the sound of blood being forced into a stiff or non-compliant ventricle during atrial systole. It coincides with the 'a' wave of the JVP. 

#### 5. Applied Physiology & Clinical Significance
*   **Atrial Fibrillation:** The coordinated contraction of the atria is lost, resulting in an absent 'a' wave on the JVP. Because the 20% active filling is lost, patients may experience fatigue and decreased exercise tolerance.
*   **Complete heart block (Third-degree AV Block):** The atria and ventricles beat independently. When the atria happen to contract against a closed tricuspid valve (during ventricular systole), massive pressure waves are transmitted to the jugular veins, seen as **Cannon 'a' waves**.
*   **Right Atrial Pressure Elevation:** An exaggerated 'a' wave or overall elevated right atrial pressure is classically seen in [[Heart failure|congestive heart failure]], [[tricuspid regurgitation]], [[pulmonary stenosis]], and obstruction of the superior vena cava.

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
