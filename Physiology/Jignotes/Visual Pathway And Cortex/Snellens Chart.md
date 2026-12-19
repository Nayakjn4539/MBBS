---
status: pending
tags: []
subject: Physiology
topic: Visual Pathway And Cortex
up: 1430
---

# Snellens Chart

# Snellen Chart and [[Visual Acuity]]

> [!warning] Diagram Alert
> standard Snellen letter chart used for visual acuity testing

## Definition and Purpose
**Visual acuity** is defined as the degree to which the details and contours of objects are perceived. It is typically quantified as the shortest distance by which two lines can be separated and still be perceived as two distinct lines. The **Snellen letter chart** is the standard clinical tool used to determine this parameter, primarily testing for distant vision. 

## Mechanism of Testing
*   **Standard Distance:** The patient views the Snellen chart from a standard distance of **20 feet** (or **6 meters**).
*   **Chart Design:** The chart consists of rows of black capital letters printed against a white background, decreasing in size from top to bottom.

## The Snellen Fraction
The results of a visual acuity test using the Snellen chart are expressed as a mathematical fraction:
*   **Numerator:** The distance from which the letters are read (always 20 feet or 6 meters).
*   **Denominator:** The greatest distance from the chart at which an individual with *normal* visual acuity can read that exact line of letters.

### Interpretation of Results

| Snellen Fraction | Clinical Interpretation | Description |
| :--- | :--- | :--- |
| **20/20** | Normal Vision | The patient can read at 20 feet what a person with normal vision reads at 20 feet. |
| **20/15** | Better than Normal Vision | The patient can read at 20 feet what a person with normal vision must be at 15 feet to read. (*Note: This indicates superior vision, not farsightedness*). |
| **20/100** | Subnormal Vision | The patient must be 20 feet away to read a line that a person with normal vision can read from 100 feet away. |

## Factors Influencing Visual Acuity
Visual acuity is a highly complex phenomenon influenced by several interacting components:
1.  **Optical factors**: The state of the image-forming mechanisms of the eye (e.g., lens curvature, corneal integrity, [[refractive errors]]).
2.  **Retinal factors**: The functional state of the photoreceptors, specifically the cones which are densely packed in the fovea centralis for maximum acuity. Diseases like **[[Age-related macular degeneration]]** progressively destroy sharp, central vision.
3.  **Stimulus factors**: Environmental conditions affecting the test, including:
    *   Illumination
    *   Brightness of the stimulus
    *   Contrast between the stimulus and the background
    *   Length of time the subject is exposed to the stimulus

## Clinical Relevance in [[Principal Cells#Pharmacology|Pharmacology]]
Various systemic medications can have adverse side effects that alter visual acuity and the [[visual pathway]]:
*   **Amiodarone** (an antiarrhythmic drug): Can cause corneal changes (keratopathy), blurred vision, glare, halos around lights, or light sensitivity.
*   **[[Aspirin#Aspirin|Aspirin]]** and **[[anticoagulants]]**: May cause conjunctival hemorrhaging or retinal hemorrhaging that actively impairs vision.
*   **Tamoxifen**: An increased risk factor for developing **maculopathy**.
*   **[[Thioridazine]]** (an antipsychotic): Can cause pigmentary changes that negatively affect visual acuity, color vision, and [[dark adaptation]].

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
