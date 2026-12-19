---
status: pending
tags: []
subject: Physiology
topic: Visual Pathway And Cortex
up: 1428
---

# Visual Acuity

### Definition of Visual Acuity
Visual acuity is defined as the degree to which the details and contours of objects are perceived. It expresses the resolving power of the eye, which is the ability of the eye to identify two closely placed points as two distinct points. The shortest distance by which two lines can be separated and still be perceived as two distinct lines is referred to as the [[minimum separable distance]].

### Anatomical and Physiological Basis
*   **Role of Photoreceptors:** Visual acuity is primarily a function of the cones.
*   **The Fovea Centralis:** The highest degree of visual acuity is achieved at the fovea centralis. The fovea is less than 0.5 millimeters in diameter, meaning maximum visual acuity occurs in less than 2 degrees of the visual field.
*   **Peripheral Vision:** Outside the foveal area, visual acuity becomes progressively poorer, decreasing more than 10-fold as the periphery is approached. This decrease occurs because more and more rods and cones connect to each single optic nerve fiber in the peripheral parts of the [[retina]].
*   **The Blind Spot:** The optic disk is the region where the [[optic nerve]] leaves the eye (located approximately 3 mm medial to and slightly above the posterior pole). Because there are no visual receptors over the disk, this area forms a physiological blind spot or [[scotoma]] in the visual field.

> [!warning] Diagram Alert
> schematic representation of the retina showing the location of the fovea centralis optic disk and the distribution density of rods and cones

### Clinical Testing of Visual Acuity
Visual acuity for distant vision is commonly evaluated using a Snellen's chart.
*   The chart consists of rows of black capital letters against a white background, read from a standard distance of 20 feet (6 meters).
*   **The Snellen Fraction:** The clinical method for expressing visual acuity uses a mathematical fraction representing the ratio of two distances.
    *   **Numerator:** The distance from which the letters are read by the patient (usually 20 feet).
    *   **Denominator:** The greatest distance from the chart at which an individual with normal visual acuity can read that specific line.

| Snellen Fraction | Clinical Interpretation | Description |
| :--- | :--- | :--- |
| **20/20** | Normal vision | The subject can read at 20 feet what a normal person reads at 20 feet. |
| **20/15** | Better than normal vision | The subject can read at 20 feet what a normal person must be at 15 feet to read. |
| **20/100** | Subnormal vision | The subject can read at 20 feet what a normal person can read at 100 feet. |
| **20/200** | Severely impaired vision | The subject can read at 20 feet what a normal person can read at 200 feet. |

*Mnemonic:* To remember the Snellen fraction setup, think **N/D = Nearness / Distance norm** (Numerator = **Nearness** of the patient to the chart, Denominator = **Distance** a normal person can stand to read it).

### Factors Influencing Visual Acuity
Visual acuity is a highly complex phenomenon influenced by multiple variables:
1.  **Optical factors:** The current state of the image-forming mechanisms of the eye (e.g., lens accommodation, corneal shape).
2.  **Retinal factors:** The state and health of the cones and the [[macula]].
3.  **Stimulus factors:** Environmental conditions such as illumination, brightness of the stimulus, contrast between the stimulus and the background, and the length of time the subject is exposed to the stimulus.

### Pathologies and Pharmacological Impacts
Certain diseases and medications can have significant adverse side effects on visual acuity:
*   **[[Age-related macular degeneration]] (AMD):** A disease in which sharp, central vision is gradually destroyed due to degeneration of the macula. It can present with a foveal-sparing scotoma in its dry form.
*   **Amiodarone:** An antiarrhythmic drug that can cause keratopathy (corneal changes), leading to complaints of blurred vision, glare, halos around lights, or light sensitivity.
*   **[[Aspirin#Aspirin|Aspirin]] and other [[anticoagulants]]:** Can cause conjunctival hemorrhaging or retinal hemorrhaging that impairs vision.
*   **Tamoxifen:** Used for breast cancer treatment; it is a known risk factor for developing maculopathy.
*   **[[Thioridazine]]:** An antipsychotic therapy that can cause pigmentary changes affecting visual acuity, color vision, and [[dark adaptation]].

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
