---
status: pending
tags: []
subject: Biochemistry
topic: Special Membrane Structures
up: 35
---

# Caveolae

**Definition and Morphology**
Caveolae (which literally translates to "little caves") are specialized, flask-shaped indentations or invaginations of the [[plasma membrane]] that project into the [[cytosol]]. When viewed under an [[electron microscope]], they appear as small, distinct pits. They are considered unusual, highly specialized derivatives of [[Lipid rafts and microdomains#Lipid Rafts|lipid rafts]] that involve both leaflets of the lipid bilayer and feature a distinct lipid composition highly enriched in [[cholesterol]] and [[glycosphingolipids]].

> [!warning] Diagram Alert
> flask shaped invagination of the plasma membrane showing caveolin dimers anchored by palmitoyl groups within a cholesterol rich lipid raft

**The Role of Caveolin Proteins**
The formation, structural framework, and stabilization of caveolae are driven by a family of cholesterol-binding integral membrane proteins known as caveolins (predominantly caveolin-1, but also caveolin-2 and caveolin-3). 

*   **Structure:** Each caveolin monomer features two globular domains connected by a hairpin-shaped hydrophobic domain that directly embeds into the cytoplasmic leaflet of the plasma membrane.
*   **Anchoring:** Caveolin is further anchored securely to the inner leaflet by three palmitoyl groups attached to its carboxyl-terminal globular domain.
*   **Membrane Curvature:** Caveolin proteins form dimers that associate tightly with cholesterol-rich regions in the membrane. The concentration and interaction of these caveolin dimers physically force the lipid bilayer to curve inward, generating the characteristic flask-like caveolar shape.

**Key Functions of Caveolae**
Caveolae are highly dynamic structures that regulate an array of vital cellular processes, including intracellular communication, [[membrane transport]], and signaling.

| Function Category | Specific Mechanisms and Examples |
| :--- | :--- |
| **Signal Transduction** | They compartmentalize and concentrate vital signaling components. Proteins localized to caveolae include the insulin receptor, various [[G Proteins\|G-proteins]], the folate receptor, and endothelial nitric oxide synthase ([[C-reactive protein in Cardiovascular disease\|eNOS]]). |
| **Macromolecular Transport** | They mediate the transport of large molecules from the luminal side of the cell. For example, the transport of [[IgA]] occurs via caveolae mediated transcytosis. |
| **Lipid Regulation** | They play a critical role in lipid metabolism by facilitating the [[endocytosis]] of cholesterol-containing [[lipoproteins]]. |
| **Pathogen Interaction** | Some pathogens hijack these structures to enter the cell; caveolae mediate the fusion and budding of specific viral particles. |

**Mnemonic to Remember Caveolae Functions**
To easily recall the diverse physiological and pathological roles of Caveolae, remember the mnemonic **CAVES**:

*   **C**holesterol-containing lipoproteins undergo endocytosis here.
*   **A**nchoring site for signaling molecules (e.g., G-proteins, insulin receptor).
*   **V**iral particles use them for fusion and budding.
*   **E**ndothelial nitric oxide synthase (eNOS) localizes to these structures.
*   **S**ecretion and transcytosis of macromolecules like IgA.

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
