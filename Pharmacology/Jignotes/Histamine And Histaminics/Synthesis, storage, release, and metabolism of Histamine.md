---
status: pending
tags: []
subject: Pharmacology
topic: Histamine And Histaminics
up: 116
---

# Synthesis, storage, release, and metabolism of Histamine

### Synthesis of [[Histamine]]
Histamine is an endogenous [[biogenic amine]] formed by the decarboxylation of the [[amino acid]] [[histidine]].
*   **Enzyme involved:** The reaction is directly catalyzed by the enzyme histidine decarboxylase.
*   **Locations of synthesis:** This enzyme is expressed in cells throughout the body, most notably in neurons, gastric parietal cells, mast cells, and [[basophils]].

### Storage of Histamine
Histamine is widely distributed in practically all mammalian tissues, with particularly high concentrations found in the [[Anantomical development of lungs|lungs]], skin, [[blood vessels]], and [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].

*   **Mast cell and Basophil Storage:**
    *   Histamine is synthesized and stored in dense secretory granules.
    *   At the normal acidic pH of the secretory granule (approximately pH 5.5), histamine is positively charged.
    *   It is ionically complexed with negatively charged acidic groups on other granule constituents, such as [[heparin]], [[chondroitin sulfate]] proteoglycans, and acidic protein.
    *   The turnover rate of histamine in these granules is characteristically slow, taking days to weeks to replenish once depleted.
*   **Non-Mast Cell Storage:**
    *   Found in the [[epidermis]], enterochromaffin-like cells of the gastric mucosa, and various neurons within the [[central nervous system]].
    *   In these locations, histamine is not extensively stored; instead, its turnover is very rapid, and it is released continuously to serve physiological functions.

### Release of Histamine
Histamine can be released via immunologic mechanisms or through direct chemical and mechanical triggers.

**1. Immunologic Release**
*   Released from storage granules via [[exocytosis]] during inflammatory or allergic reactions.
*   This process is primarily initiated by the interaction of an [[antigen]] with cell-fixed IgE antibodies on the mast cell surface.
*   It can also be triggered by complement components (such as C3a and C5a) interacting with specific surface receptors.
*   The release mechanism is highly dependent on a rise in cytosolic intracellular calcium ($Ca^{2+}$).

**2. Non-Immunologic (Chemical/Mechanical) Release**
*   Mast cell degranulation can occur due to physical tissue damage, cold, toxins, and venoms (e.g., wasp venom).
*   Many basic drugs, basic polypeptides (like kallidin and substance P), and chemical compounds can stimulate the direct release of histamine by displacing it from its ionic binding sites within the granules.
*   Unlike immunologic release, this chemical displacement is not exocytotic and does not require intracellular calcium.

> **Mnemonic for drugs causing direct non-immunologic histamine release:**
> Remember **"MVP AT PC"**
> *   **M** - [[Morphine]]
> *   **V** - [[Vancomycin]]
> *   **P** - [[Polymyxin B]] / Pentamidine
> *   **A** - [[Atropine]]
> *   **T** - Tubocurarine
> *   **P** - [[Plasma expanders]] (e.g., [[dextran]], polyvinyl pyrrolidone)
> *   **C** - Contrast media (Radiocontrast)

**3. Inhibition of Release**
*   The secretion of histamine is actively inhibited by agents that increase intracellular [[Adenylyl Cyclase-cAMP System|cAMP]] levels, such as [[beta-adrenergic agonists]] and [[methylxanthines]].

### Metabolism of Histamine
If histamine is not stored in granules, it is rapidly inactivated to prevent unwanted systemic toxicity. It is metabolized predominantly via two enzymatic pathways, and the resulting inactive metabolites are excreted in the urine.

> [!warning] Diagram Alert
> Flowchart illustrating the two enzymatic pathways of Histamine metabolism: the primary methylation pathway via Histamine-N-methyltransferase leading to N-methylimidazole acetic acid, and the secondary oxidative deamination pathway via Diamine oxidase leading to Imidazoleacetic acid riboside.

**1. Methylation Pathway (Primary)**
*   Histamine undergoes ring methylation catalyzed by the enzyme histamine-N-methyltransferase to form N-methylhistamine.
*   This intermediate is subsequently subjected to oxidative deamination by [[Monoamine Oxidase Inhibitors|monoamine oxidase]] (specifically MAO-B) to form N-methylimidazole acetic acid.

**2. Oxidative Deamination Pathway (Secondary)**
*   Histamine undergoes direct oxidative deamination catalyzed by diamine oxidase (also known as histaminase) to form imidazoleacetic acid.
*   This metabolite is then conjugated with ribose to form imidazoleacetic acid riboside.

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
