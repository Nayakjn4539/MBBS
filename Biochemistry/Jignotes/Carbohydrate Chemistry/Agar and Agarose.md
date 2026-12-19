---
status: pending
tags: []
subject: Biochemistry
topic: Carbohydrate Chemistry
up: 185
---

# Agar and Agarose

### Agar and Agarose: Structural Properties and Applications

**1. Overview and Origin**
*   **Source:** Derived from the cell walls of certain marine red algae and seaweeds.
*   **Class:** Both belong to the class of heteropolysaccharides (or [[heteroglycans]]).

**2. Structural Properties of Agar**
*   **Composition:** Agar is a complex mixture of sulfated heteropolysaccharides composed primarily of D-galactose, L-galactose derivatives, and [[glucose]].
*   **Modifications:** The carbohydrate backbone is substituted to varying degrees with negatively charged sulfate and [[pyruvate]] groups.
*   **Physical Properties:** It dissolves in water at 100Â°C (boiling) and sets into a highly viscous gel upon cooling.
*   **Digestibility:** It resists digestion by human enzymes and bacteria, allowing it to function as a dietary fiber and an ideal solidifying agent for bacterial growth.

**3. Structural Properties of Agarose**
*   **Composition:** Agarose is the highly purified fraction of agar with the fewest charged groups (minimal sulfates and pyruvates), making it a virtually uncharged polymer.
*   **Repeating Unit:** It consists of repeating disaccharide units of **D-galactose** and **3,6-anhydro-L-galactose**.
*   **Linkages:** The D-galactose is joined via a **Î²(1â†’4) glycosidic bond** to 3,6-anhydro-L-galactose, which is in turn connected to the next unit via an **Î±(1â†’3) glycosidic bond**.
*   **Conformation:** When an aqueous suspension of agarose is heated and cooled, the molecules form a double helix. Two parallel molecules twist together, trapping large amounts of water within their central cavities to form a robust, three-dimensional porous matrix (gel).

> [!warning] Diagram Alert
> repeating disaccharide unit of agarose showing d-galactose and 3,6-anhydro-l-galactose with their respective beta 1 to 4 and alpha 1 to 3 glycosidic linkages

**4. Applications in Electrophoresis**
Agarose is extensively used as an inert solid support medium for[[Biochemistry/Jignotes/Plasma Proteins/Electrophoresis]]] (specifically agarose gel electrophoresis) due to its stable porous matrix and lack of electrical charge.
*   **Separation of [[Nucleic acids]]:** It acts as a molecular sieve for the separation of [[DNA]] and RNA fragments based on their size.
*   **Techniques:** Widely utilized in critical research and diagnostic applications including DNA fingerprinting, DNA sequencing, and [[recombinant DNA technology]].
*   **Separation of [[Protein|Proteins]]:** Used as a support to separate different types of protein mixtures.

**5. Applications in Immunodiffusion and Immunoelectrophoresis**
*   **Matrix for Ag-Ab Reactions:** Agar and Agarose provide a stable, clear matrix that allows the diffusion of antigens and [[antibodies]].
*   **Immunodiffusion:** Used as a supporting medium to visualize precipitation lines formed by the specific interaction of antigens and antibodies.
*   **Immunoelectrophoresis:** Applied in techniques like crossed immunoelectrophoresis and rocket immunoelectrophoresis for the detection and characterization of [[plasma proteins]] and membrane antigens.

**6. Other Biological & Laboratory Applications**
*   **Microbial culture media:** Agar is the standard solidifying agent because bacteria cannot digest it, keeping the surface stable for colony growth.
*   **Pharmacology:** Used as capsules for certain drugs and [[vitamins]] because the dried agar easily dissolves in the stomach and remains metabolically inert.
*   **Dietary fiber:** Provides bulk to stool and relieves constipation due to its indigestibility in the human gastrointestinal tract.

### Summary Comparison: Agar vs. Agarose

| Feature | Agar | Agarose |
| :--- | :--- | :--- |
| **Composition** | Mixture containing D-galactose, L-galactose derivatives, and glucose | Alternating D-galactose and 3,6-anhydro-L-galactose |
| **Charge** | Highly charged (contains sulfate and pyruvate) | Uncharged / Neutral (minimal to no sulfates) |
| **Structure** | Heterogeneous polysaccharide | Purified, linear polymer |
| **Primary Use** | Solidifying agent in bacterial culture media, dietary fiber | Electrophoresis, Immunodiffusion, DNA sequencing |

> **Mnemonic to remember Agarose composition:**
> **A**lways **G**et **A**nother **G**el: **A**garose = **G**alactose + **A**nhydro-**G**alactose.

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
