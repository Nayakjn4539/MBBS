---
status: pending
tags: []
subject: Pathology
topic: Inflammation And Repair
up: 57
---

# Complement System - lectin

# [[Complement System]]: Lectin Pathway

## Overview of the Complement System
*   The Complement System is a critical component of [[Innate Immunity]] and plays a profound role in [[Acute Inflammation]] and host defense against Microbes.
*   It consists of a cascade of circulating [[Plasma proteins]] (primarily synthesized in the Liver) numbered C1 through C9.
*   These proteins exist in an inactive precursor state. Activation requires a series of sequential proteolytic cleavages.
*   The pivotal and decisive step in all complement activation is the proteolysis of the third component, C3.
*   Activation of C3 can occur via three major routes: the Classical Pathway, the Alternative Pathway, and the Lectin Pathway. 

## Activation Mechanism of the Lectin Pathway
*   **Trigger:** The Lectin Pathway is activated directly by microbial surface carbohydrates, completely independent of [[Antibodies]].
*   **Recognition Molecule:** Initiation occurs when a circulating plasma protein called Mannose-Binding Lectin (MBL) binds to specific carbohydrate residues (such as mannose or fructose) on the surface of invading Pathogens.
*   **Enzymatic Cascade:**
    1. Once bound to the microbial surface, MBL undergoes a conformational change that activates associated enzymes known as MBL-associated serine proteases (MASPs).
    2. Activated MASPs act on complement components, specifically cleaving C4 and C2.
    3. The resulting cleavage products (C4b and C2a) combine to form the classical C3 convertase (C4b2a).
    4. The C3 convertase rapidly splits multiple molecules of C3 into C3a and C3b, thereby entering the common terminal pathway of the Complement System.

> [!warning] Diagram Alert
> Flowchart showing the activation of the Lectin Pathway: MBL binding to microbial mannose -> activation of MASP -> cleavage of C4 and C2 -> formation of C3 convertase (C4b2a) -> cleavage of C3 into C3a and C3b -> formation of Membrane Attack Complex

## Effector Functions in [[Inflammation]] and [[Tissue Repair]]
The activation of the Lectin Pathway generates highly reactive biologically active fragments that drive the inflammatory response and assist in healing by clearing Necrotic debris and microbial agents.

| Complement Fragment | Effector Function | Description in Inflammatory Response |
| :--- | :--- | :--- |
| **C3a, C5a, C4a** | Anaphylatoxins | Stimulate the release of [[Histamine]] from Mast cells and [[Basophils]], leading to profound Vasodilation and increased Vascular permeability. |
| **C5a** | Chemotaxis | Acts as a potent chemoattractant, drawing [[Leukocyte Classification#Neutrophils\|Neutrophils]], [[Monocytes]], and [[Eosinophil Structure and Function\|Eosinophils]] along a concentration gradient to the site of Tissue injury. |
| **C3b** | Opsonization | Coats the surface of microbes or necrotic cells, acting as an Opsonin to greatly enhance target recognition and [[Phagocytosis]] by [[Macrophages]] and Neutrophils. |
| **C5b-9** | Membrane Attack Complex (MAC) | Forms a distinct pore in the lipid bilayer of the microbial cell membrane, causing osmotic influx of fluid, cell lysis, and direct microbial death. |

## Clinical Significance 
*   **MBL Deficiency:** Inherited defects in the Lectin Pathway lead to an increased susceptibility to recurrent Bacterial infections (especially encapsulated, pyogenic bacteria) in early childhood before the adaptive immune system fully matures.
*   **Role in [[Hospital Infection Control|Sepsis]]:** In overwhelming infections, massive and systemic activation of the complement cascade contributes significantly to Systemic Inflammatory Response Syndrome (SIRS) and [[Septic shock]] by generating excessive amounts of Anaphylatoxins leading to widespread endothelial dysfunction and Hypotension.
*   **Role in Healing:** By tagging necrotic cells and cellular debris with C3b via the Lectin Pathway, the complement system ensures that Phagocytes rapidly clear dead tissues, laying the essential groundwork for Tissue Repair and [[Fibrosis]].

## Mnemonics for Complement Functions
**"C-O-C-A-M"** for the roles of the Complement System:
*   **C**hemotaxis (C5a)
*   **O**psonization (**C3b** - *Remember: C3**b** **b**inds **b**acteria*)
*   **C**learance of Immune complexes
*   **A**naphylatoxins (**C3a, C4a, C5a** - *Remember: "**a**" is for **a**naphylatoxin*)
*   **M**embrane Attack Complex (**C5b-9**)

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
