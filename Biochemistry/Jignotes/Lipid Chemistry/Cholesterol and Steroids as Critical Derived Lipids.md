---
status: pending
tags: []
subject: Biochemistry
topic: Lipid Chemistry
up: 226
---

# Cholesterol and Steroids as Critical Derived Lipids

# Overview of Derived Lipids
Derived lipids are substances obtained from the hydrolysis of simple and compound lipids that still possess the general characteristics of lipids, being relatively insoluble in water and soluble in organic solvents. Major examples include [[fatty acids]], steroids, [[cholesterol]], lipid-soluble vitamins, and [[ketone bodies]].

# Steroids and the Steroid Nucleus
* **Core Structure:** All steroids contain a characteristic cyclic steroid nucleus known as the cyclopentanoperhydrophenanthrene nucleus (CPPP). 
* **Ring Composition:** It consists of a phenanthrene nucleus (Rings A, B, and C) fused to a cyclopentane ring (Ring D).
* **Sterols:** If a steroid possesses one or more hydroxyl (-OH) groups and lacks carbonyl or carboxyl groups, it is specifically termed a sterol (meaning "solid alcohol"). 

# Cholesterol: The Master Animal Sterol
Cholesterol is the most abundant and critical animal sterol, entirely absent in plants. It is widely distributed in all cells, particularly enriched in brain tissue, nervous tissue, the [[adrenal cortex]], and the liver. 

> [!warning] Diagram Alert
> chemical structure of cholesterol showing the four fused rings of the cyclopentanoperhydrophenanthrene nucleus, the C3 hydroxyl group, the C5-C6 double bond, and the C17 eight-carbon side chain

### Structural Hallmarks of Cholesterol
* **Carbon Count:** Contains 27 carbon atoms, with the molecular formula C27H46O.
* **Hydroxyl Group:** A beta-oriented hydroxyl group at C3 of Ring A. This makes the molecule a weakly amphipathic lipid.
* **Double Bond:** Present between C5 and C6 in Ring B.
* **Side Chain:** An 8-carbon branched hydrocarbon chain is attached to C17 on Ring D.
* **Methyl Groups:** Two methyl side chains are attached at C10 and C13.

### Forms of Cholesterol in the Body
* **Free cholesterol:** The unesterified form, which is amphipathic and the predominant form found in cellular membranes. 
* **Cholesteryl ester:** Formed by the esterification of a fatty acid (frequently linoleic acid) to the C3 hydroxyl group. This modification renders the molecule highly hydrophobic, making it the major storage and transport form found in plasma lipoproteins.

### Physical and Chemical Properties
* **Appearance:** Yellowish crystalline solid. Under a microscope, cholesterol crystals characteristically present as colorless, rhombic plates with notched corners. 
* **Metabolic Limitation:** The human body cannot break down the steroid ring structure to CO2 and water. The intact nucleus is instead eliminated primarily via the liver as [[bile acids]] or excreted in feces as fecal sterols like coprostanol and cholestanol.

# Functions of Cholesterol
Cholesterol is indispensable for life. You can remember its core functions using this mnemonic:
> **Mnemonic: M**y **B**ody **V**alues **S**teroids
> * **M**embranes: A vital structural component of the [[cell membrane]] that regulates membrane fluidity and permeability.
> * **B**ile acids: The exclusive precursor for [[primary bile acids]] (like [[cholic acid]] and [[chenodeoxycholic acid]]), which act as detergents to emulsify dietary fats in the intestine.
> * **V**itamin D: The precursor for [[cholecalciferol]] (Vitamin D3).
> * **S**teroids: The ultimate precursor for all [[steroid hormones]] in the body.

# Steroid Hormones Derived from Cholesterol
Cholesterol gives rise to 5 major classes of steroid hormones in the adrenal cortex, [[ovaries]], and testes. 

> **Mnemonic:** **P**lease **G**ive **M**e **A**nother **E**xam
> * **P**rogestins (e.g., [[Progesterone]])
> * **G**lucocorticoids (e.g., [[Cortisol]])
> * **M**ineralocorticoids (e.g., [[Aldosterone]])
> * **A**ndrogens (e.g., [[Testosterone]])
> * **E**strogens (e.g., Estradiol)

# Other Sterols of Biological Importance
While cholesterol dominates human physiology, other sterols play critical roles in different organisms or serve as dietary precursors.

| Sterol Name | Source/Location | Biomedical Importance |
| :--- | :--- | :--- |
| **7-Dehydrocholesterol** | Animal skin / Intestinal wall | Known as Provitamin D3. Upon exposure to UV light, Ring B opens to form Vitamin D3 (cholecalciferol). |
| **Ergosterol** | Plants, yeast, and fungi | Known as Provitamin D2. UV exposure converts it into [[Vitamins (Fat Soluble - A, D, E, K)\|ergocalciferol]] (Vitamin D2). |
| **Phytosterols** (e.g., beta-sitosterol) | Plant-based foods | Poorly absorbed in the human gut. They compete with dietary cholesterol for absorption and are actively pumped back into the intestinal lumen, effectively lowering blood cholesterol levels. |

# Clinical and Diagnostic Color Reactions
Sterols containing double bonds react with strong acids to yield characteristic color changes used in laboratory diagnostics:
* **Liebermann-Burchard reaction:** Treating a chloroform solution of cholesterol with acetic anhydride and concentrated sulfuric acid yields a **grass-green color**.
* **Salkowski test:** Mixing a chloroform solution of cholesterol with an equal volume of concentrated sulfuric acid yields a **bluish-red to violet-red color** in the chloroform layer, while the acid layer turns yellow with green fluorescence.
* **Zak's reaction:** A glacial acetic acid solution of cholesterol treated with ferric chloride and concentrated sulfuric acid yields a **red color**. This forms the basis for the colorimetric estimation of cholesterol.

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
