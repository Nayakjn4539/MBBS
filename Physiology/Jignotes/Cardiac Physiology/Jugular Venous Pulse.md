---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 181
---

# Jugular Venous Pulse

### Jugular Venous Pulse (JVP)

The Jugular Venous Pulse (JVP) represents the continuous pressure changes occurring within the right atrium across the cardiac cycle. Because there are no valves between the superior vena cava, the internal jugular vein, and the right atrium, the JVP waveform is a direct clinical reflection of Right Atrial Pressure (RAP). 

> [!warning] Diagram Alert
> normal jugular venous pulse waveform showing a c v waves and x y descents aligned with the cardiac cycle

#### Normal JVP Waveform Components
The normal JVP tracing consists of three positive deflections (waves) and two negative deflections (descents/troughs). 

**Positive Deflections (Waves)**
*   **'a' wave:** The first positive deflection.
    *   **Cause:** Produced by atrial systole (atrial contraction) which forcefully pushes blood, leading to a transient increase in Right Atrial Pressure. 
    *   **Correlation:** It coincides clinically with the fourth heart sound (S4).
*   **'c' wave:** The second positive deflection. 
    *   **Cause:** Occurs at the onset of ventricular systole. It is caused by the bulging of the closed tricuspid valve upward into the right atrium during isovolumetric ventricular contraction. The impact and pulsation of the adjacent common carotid artery against the jugular vein also contributes to this wave.
*   **'v' wave:** The third positive deflection.
    *   **Cause:** Caused by the gradual accumulation of blood in the right atrium ([[venous return]]) during atrial diastole while the tricuspid valve remains closed, leading to a slow rise in Right Atrial Pressure.

**Negative Deflections (Descents)**
*   **'x' descent:** The first negative deflection.
    *   **Cause:** Represents a rapid fall in pressure during the ventricular ejection phase. The vigorous contraction of the ventricles pulls the atrioventricular ring (AV ring) downward, expanding the atrial volume and dropping the Right Atrial Pressure.
*   **'y' descent:** The second negative deflection.
    *   **Cause:** Represents the opening of the tricuspid valve, allowing the rapid emptying of accumulated blood from the right atrium into the right ventricle.

> **Mnemonic for JVP Waves:**
> *   **A** = **A**trial contraction ('a' wave)
> *   **C** = **C**usps bulge / **C**arotid impact ('c' wave)
> *   **X** = Rela**X**ation of atrium & pulling down of AV ring ('x' descent)
> *   **V** = **V**enous return filling the atrium ('v' wave)
> *   **Y** = Empt**Y**ing of the atrium ('y' descent)

#### Applied Physiology & Clinical Significance 
Changes in the amplitude or presence of specific JVP waves are highly diagnostic for various cardiopulmonary disorders. During a normal inspiration, jugular venous pressure decreases due to the drop in intrathoracic pressure.

**Elevated JVP (Increased Right Atrial Pressure)**
A generalized elevation in the JVP column signifies increased Right Atrial Pressure and is clinically observed in:
*   Congestive heart failure (most reliable clinical sign).
*   Superior vena cava obstruction (SVC obstruction).
*   [[Tricuspid regurgitation]].

**Abnormalities of Specific Waves**

| Abnormal Wave | Clinical Presentation | Pathological Cause |
| :--- | :--- | :--- |
| **Prominent 'a' wave** | Atrium vigorously contracts against increased resistance. | Tricuspid stenosis, [[Pulmonary stenosis]]. |
| **Cannon / Giant 'a' wave** | Atrium contracts against a completely closed tricuspid valve. | Complete heart block. |
| **Absent 'a' wave** | Loss of coordinated atrial contraction. | [[Atrial fibrillation]]. |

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
