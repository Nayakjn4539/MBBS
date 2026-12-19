---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1553
---

# Edridge-Green lantern test

### Edridge-Green Lantern Test & [[Color Blindness]] Assessment

The **Edridge-Green Lantern test** is an important clinical evaluation tool utilized for the detection and classification of color blindness. It is classically employed alongside other standard diagnostic tools, such as the Ishihara chart and the Holmgren's wool matching test, to assess defects in the retinal cone systems responsible for color vision. 

#### Physiological Basis of Color Vision
Normal color vision relies on three primary colors: red, green, and blue. Individuals with normal color vision possess three fully functioning cone systems and are classified as **trichromats**. 

Color blindness is primarily an inherited abnormality (often X-linked recessive) affecting approximately 8% of white males and 0.4% of white females. The visual defect skips generations and typically appears in males of every second generation. Furthermore, color vision can be affected by specific cortical lesions in the visual cortex (e.g., area V8), leading to a condition known as **achromatopsia**, or by pharmacological side effects (e.g., sildenafil use causing transient blue-green color weakness).

#### Classification of Color Blindness
The Edridge-Green Lantern test and other color vision tests aim to classify the patient's color vision deficit into specific clinical categories:

| Classification | Pathophysiology | Clinical Characteristics |
| :--- | :--- | :--- |
| **Anomalous Trichromats** | Shifted spectral sensitivity in one pigment. | Has three cone systems, but one (usually red or green) is abnormal/shifted. |
| **Dichromats** | Absence or total malfunction of one of the three cone systems. | Matches the color spectrum by mixing only *two* primary colors. |
| **Monochromats** | Presence of only one functioning cone system. | Matches the color spectrum by varying the intensity of only *one* color. |

#### Specific Defects in Dichromats
When the lantern test or Ishihara charts are used to identify dichromatism, the defects are clinically labeled based on the missing cone system:

*   **Protanopia**: Defect in the red cone system.
*   **Deuteranopia**: Defect in the green cone system.
*   **Tritanopia**: Defect in the blue cone system (rare and shows no sexual selectivity).

*Mnemonic to remember color vision defects:*
> **P**rotan = **P**rimary color (1st) = **Red** defect
> **D**eutan = **D**ual/Second color (2nd) = **Green** defect
> **T**ritan = **T**ertiary/Third color (3rd) = **Blue** defect

#### Standard Testing Modalities
According to clinical physiology, three major tests are utilized for assessing color blindness:
1.  **Ishihara chart**: Utilizes plates containing figures made up of colored spots against a background of similarly shaped spots, designed to look identical to a color-blind individual.
2.  **Edridge-Green Lantern test**: Assesses functional color recognition. 
3.  **Holmgren's wool matching test**: Involves matching various colored strands of wool.

> [!warning] Diagram Alert
> flowchart showing the classification of color blindness into trichromats (normal and anomalous), dichromats (protanopia, deuteranopia, tritanopia), and monochromats

---
*Note: The specific operational mechanics of the Edridge-Green Lantern Test detailed immediately below are drawn from outside the provided sources and should be independently verified if required for clinical practice.*
> *External Information:* The **Edridge-Green Lantern test** specifically functions by presenting a single light source through various colored glass filters to simulate signal lights (like those used in maritime, aviation, and railway navigation). The examiner can modify the aperture size and the brightness of the light, or simulate adverse weather conditions (like fog or rain) using modifier lenses. This makes it highly functional for occupational testing, as it accurately identifies individuals who might memorize the Ishihara chart or those who have specific color weaknesses under varied real-world lighting conditions.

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
