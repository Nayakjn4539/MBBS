---
status: pending
tags: []
subject: Radiology
topic: General Radiology
up: 5
---

# Grids

# Grids in General Radiology

**Definition and Purpose**
A **grid** is a vital radiological device placed between the patient and the image receptor (cassette/detector). Its primary function is to **improve image contrast** by absorbing scattered radiation before it reaches the film. 

When an X-ray beam passes through a patient, it is partially absorbed and scattered (predominantly via the Compton effect). While the transmitted primary beam creates the useful diagnostic image, scattered radiation travels in non-parallel, divergent paths. If scatter reaches the detector, it deposits a uniform blanket of radiation that acts as background noise (fog), severely degrading contrast and obscuring anatomical details.

### Structure and Construction
A grid is constructed as a flat, thin, rectangular device containing alternating microscopic layers:
*   **Radiopaque Strips:** Made of high-atomic-number, high-density material, almost exclusively **lead** (or sometimes tantalum). These strips absorb the divergent scattered X-rays.
*   **Radiolucent Interspaces (Spacers):** Made of low-attenuation materials, typically **aluminum** or **plastic fibers**. These allow the parallel primary X-ray beam to pass through to the detector.

---

### Key Grid Parameters and Formulas

Understanding the physical properties of a grid is essential for exam preparations and clinical application. 

| Parameter | Definition & Formula | Clinical Significance |
|---|---|---|
| **Grid Ratio** | The ratio of the height of the lead strips (**h**) to the width of the radiolucent interspace (**b**).<br><br>*Formula: Grid Ratio = h / b* | **Most important parameter.**<br>Higher ratio = removes more scatter = higher image contrast.<br>However, a higher ratio requires a higher radiation dose to the patient.<br>*Typical range: 4:1 to 16:1.* |
| **Grid Frequency** | The number of grid lines (lead strips) per unit length (cm or inch).<br><br>*Formula: 1 / (b + c)*<br>*(where c = thickness of the lead strip)* | Higher frequency grids have thinner, less visible grid lines on the final image.<br>*Typical range: 25–60 lines/cm.* |
| **Selectivity** | The ratio of primary radiation transmitted through the grid to the scattered radiation transmitted. | Describes the true efficiency of the grid. Heavier grids (more lead content) generally have higher selectivity. |
| **Contrast Improvement Factor (CIF)** | The ratio of image contrast *with* a grid to the image contrast *without* a grid (measured at 100 kVp). | Quantifies the grid's ability to enhance image quality. A CIF of 1 means no improvement; most grids have a CIF between 1.5 and 2.5. |
| **Bucky Factor** | The ratio of the patient radiation dose *with* a grid to the patient dose *without* a grid. | Indicates the exact penalty in patient radiation exposure. The Bucky factor increases as the grid ratio and kVp increase. |

---

### Types of Grids

**1. Parallel (Linear) Grid**
*   **Design:** All lead strips are strictly parallel to one another along their longitudinal axis.
*   **Advantage:** Simple and inexpensive to manufacture.
*   **Disadvantage:** Subject to **Grid Cut-off** at the peripheral edges. Because the X-ray beam diverges from the focal spot, the peripheral primary rays hit the parallel lead strips at an angle and are absorbed.

**2. Crossed (Cross-Hatch) Grid**
*   **Design:** Consists of two parallel grids placed directly on top of each other, with their lead strips running perpendicular to one another.
*   **Advantage:** Extremely efficient at removing scatter from all directions (a crossed grid has a grid ratio equal to the sum of its two component grids).
*   **Disadvantage:** **Strictly prohibits tube angulation.** Any tilt of the X-ray tube will cause massive absorption of the primary beam. It also subjects the patient to the highest radiation dose.

**3. Focused Grid**
*   **Design:** The central lead strips are vertical, but the peripheral strips are progressively angled (tilted) to perfectly match the divergence of the X-ray beam. The imaginary extensions of these strips converge at a specific point called the *focal spot*.
*   **Advantage:** Eliminates peripheral grid cut-off (if used at the correct distance).
*   **Disadvantage:** Must be used at a specific Source-to-Image Distance (SID). If placed upside down or at the wrong SID, it causes severe image degradation.

**4. Moving Grid (Potter-Bucky Diaphragm)**
*   **Design:** A grid that physically moves during the X-ray exposure. The movement begins just before the X-ray tube fires and continues after the exposure finishes.
*   **Types of movement:** 
    *   *Reciprocating:* Motor-driven back-and-forth linear motion (approx. 2 cm).
    *   *Oscillating:* Electromagnet-driven circular motion.
*   **Advantage:** Completely blurs out the fine lead grid lines on the resulting radiograph, making them invisible.
*   **Disadvantage:** The mechanism requires the patient to be placed slightly further from the detector, increasing the Object-to-Image Distance (OID), which introduces slight magnification and geometric unsharpness (blur).

---

### Grid Cut-Off
**Grid cut-off** is the undesirable absorption of the *primary* diagnostic X-ray beam by the lead strips of the grid, leading to an abnormal loss of density (lightening) on the radiograph. 

*Mnemonic to remember the causes of Focused Grid Cut-off:* **UFO**
*   **U - Upside Down:** Placing a focused grid inverted. The central rays pass through, but the angled peripheral strips completely block the diverging beam. *Result: Severe peripheral cut-off (dark center, white edges).*
*   **F - Focal Distance Error (Off-Focus):** Using a focused grid at a Source-to-Image Distance (SID) other than its specified focal range. *Result: Peripheral cut-off.*
*   **O - Off-Center / Off-Level:** 
    *   *Off-Center:* The central ray of the X-ray beam is not aligned with the exact center of the grid.
    *   *Off-Level:* The grid is tilted or angled relative to the central ray.
    *   *Result: A uniform, overall loss of density across the entire image.*

---

### Clinical Usage Guidelines

As a general rule in radiology, grids should be utilized when scatter radiation becomes significant enough to degrade diagnostic quality. 
1.  **Patient Thickness:** Use a grid when examining body parts greater than **10 to 12 cm** in thickness (e.g., abdomen, pelvis, adult chest).
2.  **Tube Potential:** Use a grid when employing techniques greater than **70 kVp**. Higher kVp increases the proportion of Compton scatter reaching the detector.

**Specialized Application: Mammography**
*   Mammography uses very low kVp (e.g., 26-30 kVp), but tissue contrast is inherently extremely low.
*   Grids used here have low ratios (**4:1 or 5:1**) to balance contrast improvement with radiation dose limits. 
*   A specialized type is the **High Transmission Cellular (HTC) grid**, which is a crossed grid using copper as the absorbing strips and air as the interspace material.

---

### Alternatives to the Grid: The Air-Gap Technique

If a grid is unavailable, scattered radiation can be minimized using the **Air-Gap Technique**. 
*   **Mechanism:** By increasing the Object-to-Image Distance (OID)—moving the patient away from the detector—the divergent scattered X-rays simply miss the film, escaping into the surrounding room. 
*   **Requirement:** To compensate for the magnification and loss of sharpness caused by the large OID, the Source-to-Image Distance (SID) must also be significantly increased. 
*   **Common uses:** Chest radiography (which already uses a large SID of 180 cm) and magnification mammography.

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
