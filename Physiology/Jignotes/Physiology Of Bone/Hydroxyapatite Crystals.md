---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Bone
up: 949
---

# Hydroxyapatite Crystals

### Hydroxyapatite Crystals in Bone Physiology

**Chemical Composition and Formula**
*   The primary crystalline salts deposited within the organic matrix of bone are composed mainly of [[calcium]] and [[phosphate]].
*   The general chemical formula for these major bone salts, known as hydroxyapatite crystals, is **$Ca_{10}(PO_4)_6(OH)_2$**.
*   The relative ratio of calcium to [[phosphorus]] in these crystals can vary markedly depending on nutritional conditions, typically ranging between 1.3 and 2.0 on a weight basis.

**Morphology and Structural Organization**
*   **Shape:** They are microscopic, needle-like structures that are often shaped like long, flat plates.
*   **Dimensions:** Each crystal is approximately 400 angstroms (Å) long, 10 to 30 Å thick, and 100 Å wide.
*   **Arrangement:** The crystals lie in parallel alongside collagen fibers in the bone. 
*   **Other locations:** Beyond bone, large and dense hydroxyapatite crystals are also a major structural component of tooth enamel, where they are embedded in a meshwork of strong, insoluble protein fibers.

> [!warning] Diagram Alert
> Structure and microscopic arrangement of hydroxyapatite crystals lying in parallel alongside collagen fibers within the bone matrix

**Biomechanical Function**
*   **Tensile and Compressional Strength:** The highly organized arrangement of hydroxyapatite crystals alongside collagen fibers imparts extreme strength, hardness, and rigidity to the bone.
*   **Pathology of Loss:** When demineralization occurs, the loss of hydroxyapatite crystals leaves the collagen framework weak, ultimately making the bone brittle and highly susceptible to fractures.

**Conjugation of Additional Ions and Foreign Elements**
While calcium and phosphate form the primary crystal lattice, several other ions do not form their own distinct crystals but instead conjugate (attach) directly to the hydroxyapatite crystals. 

| Ion Category | Examples Conjugated to Hydroxyapatite |
| :--- | :--- |
| **Endogenous Ions** | [[Magnesium]], [[sodium]], [[potassium]], and carbonate ions. |
| **Foreign Heavy Metals** | [[Lead]], gold. |
| **Radioactive/Transuranic Elements** | Strontium, uranium, plutonium. |

*   **Clinical Consequence:** The ability of hydroxyapatite crystals to conjugate foreign ions becomes highly dangerous upon exposure to radioactive substances. The deposition of these materials into the bone lattice causes prolonged, localized tissue irradiation, which can eventually trigger the development of [[osteogenic sarcoma]] (bone cancer).

> **Mnemonic for endogenous ions conjugated to hydroxyapatite:**
> **M**any **S**tudents **P**refer **C**alcium
> **M**agnesium, **S**odium, **P**otassium, **C**arbonate ions.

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
