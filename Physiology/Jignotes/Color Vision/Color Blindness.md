---
status: pending
tags: []
subject: Physiology
topic: Color Vision
up: 1440
---

# Color Blindness

### Definition and Epidemiology
Color blindness is defined as the inability to distinguish certain colors, representing a partial loss of color vision. Total loss of color vision is a distinct condition known as achromatopsia. 

*   **Prevalence:** The most common form is **red-green color blindness**. It affects approximately 8% of white males and 0.4% of white females.
*   **Inheritance Pattern:** It is primarily inherited as an X-linked recessive characteristic. 
    *   Males exhibit the defect if their single [[Abnormal sex chromosome Constitutions|X chromosome]] carries the abnormal gene.
    *   Females only display the defect if both X chromosomes possess the mutation.
    *   Female children of a color-blind man become carriers; they pass the defective gene to half of their sons, causing the trait to skip generations.
    *   *Note:* Tritanopia (blue color blindness) is rare and does not demonstrate sexual selectivity.

### Classification of Color Vision
The terminology used to describe color vision deficits uses specific prefixes based on the affected cone systems: **prot-** (red), **deuter-** (green), and **trit-** (blue). 

**Mnemonic:** Remember the order of primary colors in video/light as **R-G-B** (Red, Green, Blue). 
*   **P**rotanopia = 1st color (**R**ed)
*   **D**euteranopia = 2nd color (**G**reen)
*   **T**ritanopia = 3rd color (**B**lue)

| Classification | Description | Characteristics |
| :--- | :--- | :--- |
| **Trichromats** | Normal color vision | Individuals possess all three normal cone systems. |
| **Anomalous trichromats** | Altered spectral sensitivity | Individuals have three cone systems, but the red-sensitive or green-sensitive pigment is shifted in its sensitivity. This accounts for about 6% of color-blind males. |
| **Dichromats** | Presence of only two cone systems | Individuals match the color spectrum by mixing only two primary colors. Includes protanopia, deuteranopia, and tritanopia. |
| **Monochromats** | Presence of only one cone system | Individuals match the entire color spectrum simply by varying the intensity of one color. |

### Acquired Causes of Color Vision Defects
While most color vision deficits are congenital, some are acquired through pathology or pharmacology:
*   **Cortical Lesions:** Area V8 of the visual cortex is uniquely concerned with color vision in humans. Lesions affecting this specific region result in central achromatopsia.
*   **Drug-Induced Weakness:** Sildenafil (Viagra), a medication commonly used for [[erectile dysfunction]], can produce a transient blue-green color weakness as a side effect. This happens because the drug cross-reacts and inhibits the retinal form of phosphodiesterase, alongside the penile form.

### Diagnostic Tests for Color Blindness
Several specialized tests are utilized to screen for and diagnose color vision deficiencies:
*   **Ishihara charts:** The most common diagnostic tool. It utilizes plates containing figures (often numbers) made up of colored spots set against a background of similarly shaped colored spots. The colors are intentionally chosen so that the figure blends into the background for an individual who is color blind.
*   **[[Edridge-Green Lantern test]]**.
*   **Holmgren's wool matching test**.

> [!warning] Diagram Alert
> Illustration of Ishihara chart plates showing numbers hidden within colored dots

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
