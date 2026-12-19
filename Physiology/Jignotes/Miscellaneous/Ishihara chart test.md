---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1554
---

# Ishihara chart test

### **Overview of the Ishihara Chart Test**

The Ishihara chart is the most common clinical test used to screen for [[color blindness]], specifically targeting red-green color deficiencies. 

*   The test utilizes specific plates containing figures (usually numbers or shapes) made up of colored spots.
*   These figures are set against a background of similarly shaped colored spots.
*   The colors are intentionally selected so that the figures blend into the background and appear identical to it for an individual who is color blind.

### **Principle and Interpretation**

The test differentiates between individuals with normal color vision (trichromats) and those with color vision defects (dichromats or monochromats). The precise colors and contrast are designed to exploit the specific visual gaps of color-deficient eyes.

*   **Normal Vision:** An individual with normal color vision can clearly distinguish the figure from the background due to their ability to perceive the contrasting hues.
*   **Red-Green Color Blindness:** An individual with a red-green defect will either see a completely different number hidden in the pattern or fail to see any number at all.
*   **Specific Deficits:** The test can be highly specific, distinguishing the exact type of dichromacy based on which parts of the figure the patient is able to see.

**Table: Example Readings from Ishihara Plates**

| Visual Condition | Example Plate 1 Reading | Example Plate 2 Reading |
| :--- | :--- | :--- |
| **Normal Vision** | Reads "74" | Reads "42" |
| **Red-Green Color Blindness (General)** | Reads "21" | May struggle to read entirely |
| **Protanopia (Red-Blind)** | Reads "21" | Reads only "2" |
| **Deuteranopia (Green-Blind)** | Reads "21" | Reads only "4" |

*Note: Plate examples are based on standard clinical charts where color-blind individuals perceive an alternative design completely invisible to those with normal vision.*

> [!warning] Diagram Alert
> illustration of ishihara chart plates demonstrating the colored dots and embedded numbers visible to normal versus color blind individuals

### **Classification of Color Vision Deficiencies**

To fully interpret the results of the Ishihara chart, one must understand the basic physiological classification of color blindness:

*   **Trichromats**: Individuals with normal color vision possessing all three cone systems (red, green, blue). *Anomalous trichromats* have a shift in the spectral sensitivity of one pigment (e.g., a shifted red-sensitive or green-sensitive pigment).
*   **Dichromats**: Individuals possessing only two functioning cone systems. They match the color spectrum by mixing only two primary colors.
    *   **Protanopia**: Defect in the red cone system.
    *   **Deuteranopia**: Defect in the green cone system.
    *   **Tritanopia**: Defect in the blue cone system (this is a rare defect, and the Ishihara test is primarily designed for red-green defects).
*   **Monochromats**: Individuals with only one functional cone system, who match colors merely by varying the intensity of a single color.

> **Mnemonic for Dichromacy Types:**
> Remember the order of primary colors: **R**ed, **G**reen, **B**lue = **1, 2, 3**.
> *   **Protanopia** (*Pro* = First) $\rightarrow$ **1st** color defect = **Red** blindness
> *   **Deuteranopia** (*Deutero* = Second) $\rightarrow$ **2nd** color defect = **Green** blindness
> *   **Tritanopia** (*Trito* = Third) $\rightarrow$ **3rd** color defect = **Blue** blindness

### **Other Tests for Color Blindness**

While the Ishihara chart is the clinical gold standard for quick screening, other clinical tests used for assessing color vision include:
*   **[[Edridge-Green Lantern test]]**
*   **Holmgren's wool matching test**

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
