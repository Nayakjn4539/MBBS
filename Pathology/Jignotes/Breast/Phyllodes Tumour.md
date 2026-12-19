---
status: pending
tags: []
  [
    PhyllodesTumour,
    CystosarcomaPhyllodes,
    BreastPathology,
    FibroepithelialTumour,
    StromalCellularity,
    BreastMass,
    LeafLikeArchitecture,
  ]
subject: Pathology
topic: Breast
up: 849
---

# Phyllodes Tumour

**Synonyms:** Cystosarcoma phyllodes

#### Definition and General Features

- A fibroepithelial tumour of the breast characterized by a biphasic growth pattern, consisting of an extremely hypercellular stroma accompanied by a proliferation of benign ductal structures.
- Derived from the Greek word _phyllodes_, which translates to "leaf-like", referencing its characteristic microscopic architectural pattern.
- Most are benign, but they are categorized into benign, borderline, and malignant forms based on histological features.
- Local recurrences are much more frequent than distant metastases.

#### Gross Morphology

- **Size:** Generally large, often measuring **10-15 cm** in diameter.
- **External Appearance:** Round to oval, distinctly bosselated, and generally less fully encapsulated than a [[Pathology/Jignotes/Breast/Fibroadenoma|Fibroadenoma]].
- **Cut Surface:** Grey-white, solid and firm, exhibiting:
  - Cystic cavities or slit-like, compressed spaces.
  - Areas of haemorrhage, [[Tissue Necrosis|necrosis]], and secondary degenerative changes (especially in malignant variants).
- > [!warning] Diagram Alert
  > gross appearance of a large bosselated breast mass showing a grey-white cut surface with slit like cystic spaces and focal haemorrhage

#### Microscopic Features

- **Biphasic Pattern:** Composed of both epithelial and stromal elements.
- **Leaf-like Architecture:** The defining feature is the presence of exaggerated, bulbous stromal fronds (projections) covered by epithelium protruding into cystic spaces, giving a classic **"leaf-like" pattern**.
- **Stromal component:** Exhibits marked hypercellularity (much higher than that seen in a fibroadenoma). The stromal cells can display varying degrees of pleomorphism and mitotic activity.
- **Epithelial component:** Lined by benign inner luminal [[Simple diffusion|epithelial cells]] and an outer layer of myoepithelial cells.
- > [!warning] Diagram Alert
  > microscopic view showing hypercellular stroma projecting into cystic spaces forming characteristic leaf like fronds

#### Histological Grading

Phyllodes tumours are classified into three categories: **Benign, Borderline, and Malignant**. This grading relies exclusively on the characteristics of the stromal component.

| Histological Feature        | Benign                        | Malignant                                                  |
| :-------------------------- | :---------------------------- | :--------------------------------------------------------- |
| **Stromal cellularity** | Mild to moderate              | Marked, dense overgrowth                                   |
| **Cellular atypia**     | Minimal to none               | Severe, prominent pleomorphism                             |
| **Mitotic activity**    | Low (few mitotic figures) | High                                                       |
| **Tumour margins**      | Well-circumscribed (pushing)  | Infiltrative / invasive into surrounding breast tissue |

_(Note: Borderline tumours exhibit intermediate features between benign and malignant categories.)_

#### Clinical Features and Behaviour

- Typically presents in adult females as a painless, rapidly growing, palpable breast mass.
- Can stretch the overlying skin due to rapid expansion, making it thin and shiny with dilated superficial veins.
- **Recurrence:** Highly prone to local recurrence if excised without adequately wide margins.
- **Metastasis:** About 20% of phyllodes tumours are histologically malignant. Of these, less than half metastasize.
- Spread is predominantly **haematogenous** (typically to the [[Anantomical development of lungs|lungs]] and bones) rather than via the lymphatic system (axillary lymph node involvement is rare).

#### Easy to Remember Mnemonic

To recall the hallmark features of the tumour, remember the word **LEAF**:

- **L** – **L**arge, bosselated breast mass
- **E** – **E**xaggerated stromal cellularity
- **A** – **A**typia and mitoses (used for grading)
- **F** – **F**ronds (projections forming the leaf-like pattern)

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
