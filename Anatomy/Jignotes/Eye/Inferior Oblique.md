---
status: pending
tags: []
subject: Anatomy
topic: Eye
up: 1200
---
# Inferior Oblique

### Inferior Oblique Muscle

The **inferior oblique** is one of the six voluntary [[extraocular muscles]] that control the movements of the eyeball within the bony orbit. It is unique among the orbital muscles because it is the *only* one that originates from the anterior part of the orbit rather than the posterior apex.

#### Origin and Insertion
| Feature | Anatomical Description |
| :--- | :--- |
| **Origin** | Arises from the orbital surface of the [[maxilla]] (floor of the orbit). Specifically, from a depression just lateral to the lacrimal notch at the anteromedial angle of the orbital floor. |
| **Course** | Fleshy throughout its length, it passes laterally, upwards, and backwards. It runs below the inferior rectus and then passes deep to the lateral rectus muscle. |
| **Insertion** | Inserts into the [[sclera]] behind the equator of the eyeball. The insertion is located close to the superior oblique muscle, just a little below and posterior to it. |

#### Nerve Supply
* **Motor Innervation:** Supplied by the inferior division of the oculomotor nerve (Cranial Nerve III). 
* **Clinical Significance:** The nerve to the inferior oblique is anatomically important because it gives off the thick parasympathetic (motor) root to the [[ciliary ganglion]]. This root carries preganglionic parasympathetic fibers that eventually supply the sphincter pupillae and ciliaris muscles.

#### Actions
The inferior oblique crosses the visual axis at an angle, resulting in complex, multi-axial movements:
1. **Extorsion (Primary Action):** Rotates the 12 o'clock meridian of the cornea outward (away from the nose) around the anteroposterior axis.
2. **Elevation:** Moves the pupil upward around the transverse axis.
3. **Abduction:** Moves the pupil outward (laterally) around the vertical axis.

#### Clinical Testing
To isolate and test the function of the inferior oblique muscle, the physician asks the patient to perform a specific sequence of eye movements:
*   **Step 1:** Ask the patient to track a finger **medially** (adduction). This aligns the visual axis with the muscle axis, neutralizing the superior and inferior recti.
*   **Step 2:** Ask the patient to look **upward** (elevation). If the eye elevates successfully while adducted, the inferior oblique is functioning normally.

#### Important Mnemonics
*   **Nerve Supply:** ***"LR6 SO4 rest 3"***
    *   **L**ateral **R**ectus = CN VI (Abducent)
    *   **S**uperior **O**blique = CN IV (Trochlear)
    *   All the **rest** (including the Inferior Oblique) = CN III (Oculomotor).
*   **Action (Torsion):** ***"SINs"***
    *   **S**uperior muscles **IN**tort (Superior Oblique, Superior Rectus).
    *   Therefore, the *Inferior* muscles (Inferior Oblique, Inferior Rectus) **EXtort**.

> [!warning] Diagram Alert
> origin course and insertion of the inferior oblique muscle on the eyeball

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
