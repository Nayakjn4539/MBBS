---
status: pending
tags: []
subject: Dermatology
topic: Genodermatoses
up: 247
---

# Incontinentia Pigmenti

**Incontinentia Pigmenti** (also known as **Bloch-Sulzberger syndrome** or **Bloch-Siemens syndrome**) is a rare, inherited genetic ectodermal disease that affects the skin, along with multiple other organs of ectodermal and neuroectodermal origin.

#### Genetics and Pathogenesis
*   **Inheritance Pattern:** Transmitted as an **X-linked dominant** trait. 
*   **Genetic Defect:** Caused by a mutation or rearrangement in the **NEMO gene**. The most frequently identified alteration is the **exon 4-10 deletion**. 

#### Cutaneous Manifestations
The hallmark cutaneous feature of the disease is a striking visual distribution that rigidly follows **Blaschko lines**. These lines trace the precise pathways of cell migration during embryologic development. 

The shapes of these lines vary distinctively based on the anatomical location:

| Anatomical Site | Characteristic Pattern |
| :--- | :--- |
| **Scalp** | Spiraled pattern |
| **Upper spine** | V-shaped pattern |
| **Abdomen** | S-shaped pattern |
| **Lower limbs** | Perpendicular pattern |

*Note: While the disease progresses through various morphological stages, the **late pigmentary stage** is classically prominent, leaving characteristic swirling or linear hyperpigmentation mapping the lines of Blaschko.*

> [!warning] Diagram Alert
> illustration of the human body mapping the spiraled, v-shaped, s-shaped, and perpendicular patterns of blaschko lines
> [!warning] Diagram Alert
> clinical photograph demonstrating the swirling hyperpigmented macular lesions of late pigmentary incontinentia pigmenti

#### Extracutaneous Involvement
Because the underlying defect involves widespread ectodermal tissue, patients frequently present with systemic manifestations alongside the skin findings:
*   **Central nervous system anomalies** (CNS)
*   **Ocular defects** (particularly involving the [[lens]] and the eyes in general)
*   **Dental anomalies** (involving the teeth)

> **Mnemonic for Incontinentia Pigmenti Systemic Features:**
> Remember the acronym **"SECT"** to recall the involved tissues derived from the ectoderm:
> *   **S**kin (Follows Blaschko lines)
> *   **E**yes (Lens abnormalities)
> *   **C**NS (Central nervous system anomalies)
> *   **T**eeth (Dental anomalies)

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
