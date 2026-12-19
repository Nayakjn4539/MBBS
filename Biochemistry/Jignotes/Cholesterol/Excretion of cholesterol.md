---
status: pending
tags: []
  [
    Cholesterol,
    BileAcids,
    EnterohepaticCirculation,
    Coprostanol,
    Cholestanol,
    SteroidHormones,
    VitaminD,
  ]
subject: Biochemistry
topic: Cholesterol
up: 396
---

# Excretion of cholesterol

### Degradation and Excretion of Cholesterol

The human body lacks the enzymes capable of catabolizing the `steroid nucleus (`cyclopentanoperhydrophenanthrene ring) into carbon dioxide and water. Because the ring structure cannot be degraded, the intact `steroid nucleus` must be eliminated from the body.

In a healthy adult, approximately 1 gram of `cholesterol` is eliminated from the body per day. This elimination occurs almost exclusively via the `feces in two roughly equal proportions: half as neutral `fecal sterols and half as [[bile acids]].

#### 1. Excretion as Neutral Sterols (Direct Biliary and Intestinal Excretion)

A significant portion of `cholesterol` is eliminated unchanged or reduced into neutral sterols.

- **Direct Biliary Secretion:** `Cholesterol` is secreted directly into the [[bile]], which then transports it into the `intestine for elimination.
- **Unabsorbed Dietary Intake:** Some dietary cholesterol simply passes through the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] without being absorbed and is excreted in the feces.
- **Bacterial Modification:** Once in the `large intestine, unabsorbed `cholesterol`and biliary`cholesterol`are acted upon by enzymes of the`intestinal bacteria. These bacteria reduce `cholesterol` into neutral `fecal sterols`, predominantly coprostanol and `cholestanol. `Coprostanol` constitutes the principal sterol found in human feces.

#### 2. Conversion to Bile Acids (Major Catabolic Pathway)

The conversion of `cholesterol` into `bile acids` is the main catabolic pathway for `cholesterol` disposal.

- **Hepatic Synthesis:** In the `liver, `cholesterol`is converted into the primary`bile acids`, mainly [[cholic acid]] and [[chenodeoxycholic acid]]. The rate-limiting step of this conversion is catalyzed by the [[cytochrome P450]] enzyme `7-alpha-hydroxylase (CYP7A1).
- **Conjugation:** These primary `bile acids` are conjugated with the amino acids [[glycine]] or `taurine to form [[bile salts]] (e.g., `glycocholic acid or `taurocholic acid), which are then secreted into the `bile`.
- **Secondary Bile Acid Formation:** In the `intestine`, `bacterial flora can deconjugate and dehydroxylate these compounds at carbon-7 to produce secondary `bile salts`, such as `deoxycholic acid and `lithocholic acid.

#### The Role of [[Enterohepatic Circulation]]

While the synthesis of `bile acids` is the primary way the body breaks down `cholesterol`, the body is highly efficient at recycling them.

- About 98-99% of `bile salts` secreted into the `intestine` are actively reabsorbed in the `terminal ileum and returned to the `liver`via the`portal vein. This continuous loop is known as the `enterohepatic circulation`.
- Only a small fraction—roughly 0.5 grams per day—escapes reabsorption and is lost in the feces. This fecal excretion of `bile salts` serves as the major physiological route for the permanent removal of the `steroid ring from the body.

#### Alternative Physiological Fates of Cholesterol

Aside from excretion, a small percentage of `cholesterol` is utilized as an essential precursor for highly active biological molecules. While not "excreted," the `cholesterol` consumed in these pathways is permanently altered:

- **[[Steroid Hormones]]:** `Cholesterol` is the precursor for all five classes of `steroid hormones`, including [[glucocorticoids]] (e.g., [[cortisol]]), [[mineralocorticoids]] (e.g., [[aldosterone]]), and the `sex hormones ([[androgens]], [[estrogens]], and [[progestins]]).
- **[[Vitamin D]]:** In the `skin, ultraviolet light converts `7-dehydrocholesterol (a `cholesterol` derivative) into `vitamin D3 ([[cholecalciferol]]).

> [!warning] Diagram Alert
> Flowchart demonstrating the metabolic fates of cholesterol, showing its conversion to bile acids, steroid hormones, vitamin D, and its direct excretion into the intestine to form coprostanol and cholestanol

### Summary of Fates of Cholesterol

| Metabolic Product             | Primary Site of Formation   | Fate / Function                                                     |
| ----------------------------- | --------------------------- | ------------------------------------------------------------------- |
| [[Primary bile acids]]        | `Liver`                     | Secreted into `intestine` to emulsify fats; partial fecal excretion |
| `Coprostanol` / `Cholestanol` | `Intestine`                 | Excreted directly in feces as neutral `fecal sterols`               |
| `Steroid hormones`            | [[Adrenal cortex]], `Gonads | Enter systemic circulation as `endocrine signals                    |
| `Vitamin D3`                  | `Skin`                      | Functions in [[calcium homeostasis]] and bone health                |

---

**Mnemonic to remember the fates and excretory products of cholesterol:**
**"Cholesterol Becomes Steroid Vehicles" (C-B-S-V)**

- **C**oprostanol (Fecal excretion product of unabsorbed cholesterol)
- **B**ile Acids/Salts (Major catabolic and excretory route)
- **S**teroid Hormones (Cortisol, Aldosterone, Estrogen, Testosterone)
- **V**itamin D (Cholecalciferol)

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
