---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1552
---

### Holmgren's Wool-Matching Test

**Overview**
The Holmgren's wool-matching test is a clinical diagnostic tool utilized in the assessment of [[color blindness]] (color vision deficiency). It is historically and practically categorized alongside other standard vision tests to evaluate the integrity of the retinal cone systems and neural pathways responsible for color vision.

#### Clinical Application & Associated Tests
To comprehensively assess color vision, the Holmgren's wool-matching test is often discussed or used in conjunction with other standard diagnostic evaluations:
*   **Ishihara chart**: The most common test for color blindness, utilizing plates with figures made of colored spots on a background of similarly shaped/colored spots to detect red-green deficiencies. 
*   **[[Edridge-Green Lantern test]]**: Another recognized clinical evaluation tool for identifying color vision deficits.
*   **Holmgren's wool-matching test**: Requires the patient to match variously colored skeins of wool, assessing their ability to correctly perceive and group identical shades and hues.

> [!warning] Diagram Alert
> Flowchart illustrating the clinical diagnostic tests for color blindness, showing the use of Holmgren's wool-matching test alongside the Ishihara chart and Edridge-Green Lantern test

#### Pathophysiology of the Tested Condition (Color Blindness)
The Holmgren's wool-matching test aids in identifying the specific type of color blindness a patient suffers from. Color vision relies on the mixing of three primary colors: red, green, and blue. Deficits fall into the following physiological classifications:

*   **Trichromats**: Individuals with normal color vision who possess all three functional cone systems. *Anomalous trichromats* (approx. 6% of color-blind males) have a shift in the spectral sensitivity of the red- or green-sensitive pigment.
*   **Dichromats**: Individuals with only two functional cone systems. They match the color spectrum by mixing only two primary colors. Subtypes include:
    *   **Protanopia**: Defect of the red cone system.
    *   **Deuteranopia**: Defect of the green cone system.
    *   **Tritanopia**: Defect of the blue cone system (rare, lacks sexual selectivity).
*   **Monochromats**: Individuals with only one functional cone system who match colors by varying the intensity of only one color.
*   **Achromatopsia**: Loss of color vision due to a lesion in area V8 of the visual cortex.

#### Genetics and Epidemiology
*   **Inheritance Pattern**: Abnormal color vision is typically an inherited abnormality linked to the [[Abnormal sex chromosome Constitutions|X chromosome]] (recessive and X-linked characteristics).
*   **Prevalence**: Affects approximately 8% of white males and 0.4% of white females. Females exhibit the defect only when both X chromosomes contain the abnormal gene, but act as carriers.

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
