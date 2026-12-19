---
status: pending
tags: []
subject: Physiology
topic: Color Vision
up: 1434
---

# Dark Adaptation

Dark adaptation is the physiological process by which the [[retina]] becomes progressively more sensitive to light after a person moves from a brightly lit environment into darkness. During this process, the overall visual sensitivity of a dark-adapted retina can increase by up to 10,000 times compared to its light-adapted state. 

#### Mechanism of Action
The process fundamentally relies on the biochemical regeneration of photopigments within the photoreceptors, specifically the rods which mediate scotopic vision (night vision). 
1. **Photopigment Bleaching:** In bright light, [[Photopigments and Rhodopsin|rhodopsin]] (the photosensitive pigment in rods) is continually broken down (bleached) into all-trans retinal and opsin.
2. **Photopigment Regeneration:** When placed in the dark, the bleached rhodopsin molecules gradually regenerate back into their active 11-cis retinal configuration. 
3. **Sensitivity Shift:** As rhodopsin stores rebuild, the firing threshold for the rods decreases, restoring high-sensitivity rod vision.

> [!warning] Diagram Alert
> Flowchart showing the breakdown of Rhodopsin to all-trans retinal in light, and its regeneration to 11-cis retinal in the dark

#### Topographical Sensitivity
*   The concentration of rods is highest in an area approximately 15 to 20 degrees peripheral to the fovea centralis. 
*   Consequently, the dark-adapted retina is most sensitive to light in this paramacular region, meaning dim objects are best seen by looking slightly away from them rather than directly at them.

#### Factors Affecting Dark Adaptation
*   **Intensity of Previous Light:** Exposure to intensely bright light causes deeper bleaching of rhodopsin, thus requiring more time for full dark adaptation to occur.
*   **Duration of Previous Light:** Prolonged exposure to bright environments proportionally extends the recovery time. 
*   **Wavelength of Previous Light:** Rods are relatively insensitive to long-wavelength light (e.g., red light), whereas cones are highly stimulated by it.

| Feature | Characteristics in Dark Adaptation |
| :--- | :--- |
| **Primary Receptors** | Rods |
| **Primary Photopigment** | Rhodopsin (Visual Purple) |
| **Maximal Retinal Sensitivity** | 15–20 degrees from the fovea centralis |
| **Time Required for Full Adaptation**| Approximately 20 minutes |
| **Magnitude of Sensitivity Change** | Up to 10,000-fold increase |

#### Clinical and Applied Physiology

**1. Use of Red Goggles**
Aircraft pilots and radiologists who must frequently transition between bright light and dim environments utilize red goggles when in brightly lit rooms. 
*   *Physiological basis:* Because rods are largely insensitive to red wavelengths, red light does not bleach rhodopsin. 
*   *Result:* The cones allow the individual to see in the bright room, while the rods remain completely dark-adapted. When entering a dark room, the individual does not have to wait the standard 20 minutes for dark adaptation to occur.

**2. Vitamin A Deficiency and Night Blindness**
[[Vitamin A]] is a strictly necessary precursor for the synthesis of retinine (retinal), the chromophore portion of rhodopsin. 
*   **Pathology:** A lack of dietary Vitamin A severely impairs the regeneration of rhodopsin.
*   **Clinical Presentation:** This leads to [[Retinitis Pigmentosa and Night Blindness|night blindness]] (also clinically known as nyctalopia), characterized by a severely impaired ability to achieve dark adaptation and poor vision in evening or low-light conditions.

> **Mnemonic for Night Blindness:**
> **V**ery **D**ark **N**ights **A**re **R**ough
> **V**itamin **A** **D**eficiency causes **N**ight blindness because **R**hodopsin cannot **R**egenerate.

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
