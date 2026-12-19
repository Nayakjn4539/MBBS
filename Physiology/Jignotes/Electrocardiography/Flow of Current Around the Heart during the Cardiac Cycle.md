---
status: pending
tags: []
subject: Physiology
topic: Electrocardiography
up: 251
---

# Flow of Current Around the Heart during the Cardiac Cycle

#### Basic Principles of Electrical Flow
* The heart functions as a syncytial mass of [[cardiac muscle]].
* In a resting state, the exterior of the muscle cells is electropositive, while the interior is electronegative.
* As soon as a region of the cardiac syncytium undergoes depolarization, negative charges leak to the outside of the depolarized muscle fibers, rendering the surface electronegative.
* The remaining surface of the heart, which is still in a state of polarization, remains electropositive.
* Electrical current always flows from the depolarized (electronegative) areas toward the polarized (electropositive) areas through the surrounding extracellular fluids.

#### Sequence of Ventricular Depolarization
* The cardiac impulse first arrives in the ventricles at the ventricular septum.
* Shortly after reaching the septum, the impulse spreads to the inside surfaces of the remainder of the ventricles.
* This specific sequence of depolarization provides electronegativity on the insides of the ventricles and electropositivity on their outer walls.

#### Current Flow Through the Body as a Volume Conductor
* Because the body fluids are excellent conductors of electricity, the entire body acts as a volume conductor.
* As the ventricles depolarize, electrical current flows through the fluids surrounding the ventricles along elliptical paths.
* Because significantly more current flows downward than upward, algebraically averaging all the elliptical lines of current flow reveals that the mean current flow occurs with negativity toward the base of the heart and positivity toward the apex of the heart.
* Therefore, the summated vector of the generated potential during most of the ventricular depolarization process points in a direction from the base toward the apex.

> [!warning] Diagram Alert
> A cross-section of the chest showing the flow of current around partially depolarized ventricles, highlighting the elliptical lines of current flow traveling from the electronegative base of the heart to the electropositive apex

#### Recording Electrical Potentials
* An electrical meter connected with its negative terminal on an area of depolarization and its positive terminal on a still-polarized area will record a positive voltage.
* Because the overall current flows from the base of the heart to the apex of the heart, electrodes placed on the skin on opposite sides of the heart can capture these voltage differences to form an electrocardiogram.

> **Mnemonic to remember the normal direction of current flow during ventricular depolarization:**
> **B**ase is **B**ad (Negative) ➔ **A**pex is **A**wesome (Positive)
> Current flows from **B**ase to **A**pex!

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
