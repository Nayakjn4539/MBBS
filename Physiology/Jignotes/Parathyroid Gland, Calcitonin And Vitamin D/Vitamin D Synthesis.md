---
status: pending
tags: []
  [
    Vitamin_D,
    Calcitriol,
    Endocrinology,
    Parathyroid_Gland,
    Calcium_Homeostasis,
    Bone_Metabolism,
  ]
subject: Physiology
topic: Parathyroid Gland, Calcitonin And Vitamin D
up: 965
---

# Vitamin D Synthesis

### Stages of Vitamin D Synthesis

The production of biologically active [[Vitamin D]] requires a sequence of biochemical conversions spanning three different anatomical sites: the skin, the liver, and the [[kidney]].

**1. Synthesis in the Skin**

- **Precursor:** `7-dehydrocholesterol is naturally present in the [[epidermis]].
- **Reaction:** Upon exposure to [[Radiation Carcinogenesis|ultraviolet light]] (UV radiation from sunlight), `7-dehydrocholesterol` undergoes a non-enzymatic, photolytic conversion.
- **Product:** The resulting molecule is [[cholecalciferol]] (also known as `vitamin D3).
- **Alternative Source:** `Cholecalciferol` can also be obtained directly from dietary sources, bypassing this cutaneous step.

**2. Hydroxylation in the Liver**

- **Transport:** `Cholecalciferol` enters the bloodstream and binds to vitamin D-binding protein (`DBP) for transport to the liver.
- **Enzyme:** In the [[Bilirubin Metabolism|hepatocytes]], it is acted upon by `25-hydroxylase, an enzyme belonging to the `cytochrome P450 superfamily.
- **Product:** The enzyme adds a hydroxyl group at the 25-carbon position to form `25-hydroxycholecalciferol (also known as `calcidiol or 25-(OH)D3).
- **Clinical Significance:** Hepatic `25-hydroxylase` is constitutively expressed and lacks feedback regulation. Therefore, measuring plasma levels of `25-hydroxycholecalciferol` is the most accurate clinical test to assess a patient's overall `vitamin D status.

**3. Final Activation in the Kidneys**

- **Location:** The final conversion occurs in the cells of the `proximal convoluted tubules of the kidney.
- **Enzyme:** `1Î±-hydroxylase (coded by the `CYP27B1 gene).
- **Product:** The enzyme hydroxylates the molecule at the 1-carbon position, yielding [[1,25-dihydroxycholecalciferol]] (also known as [[Vitamins (Fat Soluble - A, D, E, K)|calcitriol]] or 1,25-(OH)2D3). This is the most potent, biologically active form of vitamin D.

**Alternative Inactivation Pathway**
When plasma calcium levels are high, the production of active `calcitriol` is suppressed. Instead, the kidneys utilize a different enzyme, `24-hydroxylase, to convert `25-hydroxycholecalciferol`into`24,25-dihydroxycholecalciferolâ€”a relatively inactive metabolite that gets excreted.

**Extra-Renal Synthesis**
While the kidneys are the primary site of final activation, trace amounts of `1,25-dihydroxycholecalciferol` can also be synthesized locally by the `placenta, [[keratinocytes]] in the skin, and [[macrophages]].

> [!warning] Diagram Alert
> flowchart showing the multi-organ synthesis of vitamin d from 7-dehydrocholesterol in the skin to the active 1,25-dihydroxycholecalciferol in the kidney

### Regulation of 1Î±-Hydroxylase Activity

The primary control point for vitamin D synthesis is the tight regulation of `1Î±-hydroxylase` within the kidneys. The body carefully adjusts the activity of this enzyme to maintain strict [[calcium homeostasis]] and [[phosphate homeostasis]].

| Regulatory Factor                             | Effect on `1Î±-hydroxylase` | Mechanism / Trigger                                                                                                                                 |
| :-------------------------------------------- | :-------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------- |
| **[[Parathyroid hormone]] (`PTH)**            | **Stimulates**              | Secreted by [[chief cells]] of the [[parathyroid glands]] in response to [[hypocalcemia]]. `PTH` strongly upregulates `1Î±-hydroxylase` expression. |
| **Hypocalcemia**                              | **Stimulates**              | Directly triggers `PTH` release, which in turn drives synthesis of active `vitamin D` to increase intestinal calcium absorption.                    |
| **[[Hypophosphatemia]]**                      | **Stimulates**              | Low plasma phosphate directly stimulates `1Î±-hydroxylase` (likely by reducing `FGF23 levels).                                                      |
| **1,25-dihydroxycholecalciferol**             | **Inhibits**                | Exerts direct **negative feedback** on its own production by inhibiting `1Î±-hydroxylase` gene transcription.                                       |
| **Fibroblast growth factor 23 (`FGF23`)** | **Inhibits**                | A peptide hormone produced by [[osteocytes]] in response to high phosphate. Inhibits `1Î±-hydroxylase` to prevent further phosphate absorption.     |

### Fun Mnemonic for Vitamin D Synthesis Pathway

To remember the sequence of organs involved in the activation of Vitamin D, remember:
**"Some Livers Know"**

- **S**ome = **S**kin (makes `Vitamin D3`)
- **L**ivers = **L**iver (adds 25-OH to make `Calcidiol`)
- **K**now = **K**idneys (adds 1-OH to make active `Calcitriol`)

Another way to remember the hydroxylations:
_The Liver comes first anatomically in the blood flow from the gut (25 is a bigger number, done first), then the Kidneys finish the job to make you #1 (adds the 1-OH to make 1,25)._

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
