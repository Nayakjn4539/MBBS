---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 186
---

# Glycosides

### Definition and Structure of Glycosides
Glycosides are complex carbohydrate derivatives formed when the hemiacetal or hemiketal hydroxyl group of the anomeric carbon of a monosaccharide reacts with a hydroxyl (-OH) or amino (-NH2) group of another molecule.

A complete glycoside molecule consists of two distinct parts:
*   **Carbohydrate moiety:** The sugar component (e.g., glucose, galactose).
*   **Non-carbohydrate moiety:** Also known as the **aglycone** (or genin). The aglycone can vary from simple substances like [[methyl alcohol]], phenol, and [[glycerol]] to highly complex structures like sterols, anthraquinones, and nitrogenous bases (e.g., adenine).

> [!warning] Diagram Alert
> structural drawing showing a sugar molecule connected to an aglycone moiety via a glycosidic bond

### Nomenclature
Glycosides are named according to the specific carbohydrate they contain:
*   If the sugar is glucose, it forms a **glucoside**.
*   If the sugar is galactose, it forms a **galactoside**.

### Types of Glycosidic Bonds
Depending on the functional group of the aglycone that attaches to the sugar, the linkages are classified as:
1.  **O-glycosidic bond**: The sugar is attached to an oxygen atom of an alcohol or phenol group (-OH). *Example: linkage to sterols or bilirubin.*
2.  **N-glycosidic bond**: The sugar is attached to a nitrogen atom of an amine group (-NH2). *Example: linkage to [[Purine|purine]] and [[pyrimidine]] bases to form nucleotides and [[nucleic acids]].*

### Chemical and Physical Properties
*   **Non-reducing nature:** Glycosides **do not reduce Benedict's reagent**. The formation of the glycosidic bond masks the free functional carbonyl group (aldehyde or ketone), stripping the sugar of its reducing properties.
*   **Hydrolysis:** The glycosidic bond can be broken down by boiling with dilute acids or by specific [[Enzyme|enzymes]].
*   **Isomer differentiation:** Enzyme hydrolysis is uniquely specific and is used to distinguish between alpha and beta forms:
    *   **Alpha-glycosides** are exclusively hydrolyzed by maltase (derived from yeast).
    *   **Beta-glycosides** are exclusively hydrolyzed by emulsin (derived from almonds).

### Biomedically Important Glycosides
Glycosides have profound pharmacological and therapeutic significance. Many important drugs, spices, and animal tissue constituents belong to this class.

| Glycoside | Aglycone Component | Biomedical Importance / Clinical Application |
| :--- | :--- | :--- |
| **Cardiac glycosides** (e.g., [[Digoxin]], Digitoxin) | Steroid | Powerful cardiac stimulants; increase heart muscle contraction and are primarily used in the treatment of [[Heart failure\|congestive heart failure]]. |
| **Ouabain** | Steroid (from *Strophanthus sp.*) | Acts as a strong sodium pump inhibitor; it inhibits active transport of Na+ ([[Na+-K+ ATPase]]) in cardiac muscle. |
| **Phlorhizin** | Phloretin (from apple tree root/bark) | Blocks the transport of sugar across the mucosal cells of the small intestine and renal tubular epithelium by displacing Na+ from carrier proteins. It experimentally produces renal glycosuria. |
| **[[Streptomycin]]** | - | A well-known antibiotic used effectively in the treatment of [[tuberculosis]]. |
| **Anthracycline glycosides** | - | Used in anti-cancer therapy. Examples include [[Daunorubicin]] (used for [[leukemia]]) and [[Doxorubicin]] (used for a wide range of cancers). |
| **Glucovanillin** | Vanillin | A natural substance that imparts vanilla flavor. |
| **Plant indican** | Indoxyl | Utilized as an industrial and laboratory stain. |

> **Mnemonic for Clinically Important Glycosides:**
> To easily remember the major medical glycosides and their actions, use **"D O P S"**:
> *   **D**igoxin (Heart failure treatment)
> *   **O**uabain (Pump inhibitor - Na+/K+ ATPase)
> *   **P**hlorhizin (Produces renal glycosuria)
> *   **S**treptomycin (antibiotic for TB)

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
