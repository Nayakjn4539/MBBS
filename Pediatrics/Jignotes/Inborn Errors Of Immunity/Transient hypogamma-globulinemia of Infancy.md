---
status: pending
tags: []
subject: Pediatrics
topic: Inborn Errors Of Immunity
up: 479
---

### Transient Hypogammaglobulinemia of Infancy

**[[Transient hypogamma-globulinemia of Infancy#Transient Hypogammaglobulinemia of Infancy|Transient hypogammaglobulinemia of infancy]]** is a temporary [[Acquired Immunodeficiency Syndrome|immunodeficiency]] characterized by a delayed onset of endogenous immunoglobulin production in young children. 

#### Pathophysiology
*   **Physiological Nadir**: Normal infants naturally experience a phase of **physiological hypogammaglobulinemia** between *3 and 6 months of age*.
*   **Mechanism**: During this timeframe, the **transplacentally acquired maternal IgG** has been catabolized and cleared from the infant's circulation, while the infant's own endogenous **immunoglobulin production** has not yet adequately begun.
*   **Disease Manifestation**: In a subset of infants, this physiological dip is abnormally prolonged and can last up to *18 to 24 months of age*, resulting in the condition classified as **transient hypogammaglobulinemia of infancy**.

> [!warning] Diagram Alert
> Line graph showing the decline of maternal IgG from birth and the delayed rise of the infant's endogenous IgG, illustrating the prolonged "trough" or nadir representing transient hypogammaglobulinemia of infancy

#### Laboratory Diagnosis
*   **Serum IgG levels**: Show a significant decrease. It is highly critical that **serum immunoglobulin levels** in infancy and early childhood are strictly interpreted in the context of **age-related nomograms** to accurately distinguish between normal physiological levels and true pathological states.
*   **B cell numbers**: The absolute count of **[[B cells]]** (CD19+ cells) remains perfectly *normal*.

#### Differential Diagnosis
The primary differential diagnosis for this condition is **[[X-linked agammaglobulinemia]]** (**XLA**), which is a more severe, lifelong **inborn error of immunity**. 

| Feature | Transient hypogammaglobulinemia of infancy | X-linked agammaglobulinemia (XLA) |
| :--- | :--- | :--- |
| **Serum IgG** | Low (prolonged nadir) | Severely low or absent |
| **B cell numbers** | *Normal* | Absent or severely reduced |
| **Resolution** | Spontaneous recovery by 18–24 months | Lifelong condition |

#### Prognosis
*   The long-term **[[Necrotizing Fasciitis#Prognosis|prognosis]]** for children with this condition is *excellent*. 
*   These children naturally recover over time without permanent immunological deficits as their endogenous **immune system** matures and begins adequate production of antibodies.

#### Mnemonic
To easily remember the core features, use the acronym **THI**:
*   **T** - *Time-limited* (Spontaneous recovery usually occurs by 18–24 months).
*   **H** - *Healthy* **B cells** (Normal **B cell numbers**, differentiating it from **XLA**).
*   **I** - *IgG* is temporarily low (Due to delayed endogenous production after **maternal IgG** depletion).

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
