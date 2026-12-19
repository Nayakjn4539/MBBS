---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1555
---

# Snellen chart test

### Visual Acuity

Visual acuity expresses the resolving power of the eye, which is the degree to which the details and contours of objects are perceived. It is physiologically a function of the cones located in the [[retina]]. It is classically defined by the minimum separable distance, which is the shortest distance by which two lines or points can be separated and still be perceived as distinct individual objects. 

### The Snellen Chart 

The Snellen chart is the standard clinical tool used for testing distant visual acuity. 

#### Principle of the Chart
*   The letters on the Snellen chart are specifically designed so that the width of each line or gap in a letter subtends an angle of exactly **1 minute** at the nodal angle (the optical center of the eye).
*   Consequently, for any two closely placed points to be distinguished, the minimum separable distance must draw an angle of at least 1 minute at the nodal angle.

> [!warning] Diagram Alert
> Illustration showing a Snellen chart letter 'E' with lines demonstrating how the width of the letter's gaps and strokes subtend an angle of 1 minute at the nodal point of the eye

#### Structure and Procedure
*   The chart contains rows of black capital letters set against a white background.
*   The size of the letters progressively decreases from top to bottom.
*   Each row is designated by a number (e.g., 60, 36, 24, 18, 12, 9, 6, and 5) that depicts the distance in meters at which a completely normal eye should be able to read those specific letters.
*   **Procedure:** The subject is positioned at a standard fixed distance of **6 meters** (or **20 feet**) from the chart. Each eye is tested separately by covering the opposite eye. The lowest row the patient can successfully read is recorded.

### Interpretation and Scoring

The clinical method for expressing visual acuity relies on a mathematical fraction that represents the ratio of two distances.

**Formula:** **V = d / D**
*   **d (numerator):** The distance at which the letters are read by the patient (standardized at 6 meters or 20 feet).
*   **D (denominator):** The greatest distance at which an individual with normal visual acuity can read that same line.

| Visual Acuity Score (Meters) | Visual Acuity Score (Feet) | Clinical Interpretation |
| :--- | :--- | :--- |
| **6/6** | **20/20** | **Normal vision**. The patient reads at 6 meters what a normal eye reads at 6 meters. |
| **6/5** | **20/15** | **Supernormal vision** (better than normal, not to be confused with farsightedness). The patient reads at 6 meters what a normal eye must be 5 meters away to read. |
| **6/18** | **20/60** | **Subnormal vision**. The patient must be 6 meters away to read what a normal eye can see from 18 meters away. |
| **6/60** | **20/200** | **Severe Subnormal vision**. The patient can only read at 6 meters (20 feet) what a normal eye can read at 60 meters (200 feet). |

> **Mnemonic for the Snellen Fraction (d/D):**
> *Little **d** is the **d**istance you stand (always 6m or 20ft).*
> *Big **D** is what the normal eye **D**emands.*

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
