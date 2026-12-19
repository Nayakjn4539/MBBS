---
status: pending
tags: []
subject: Biochemistry
topic: Cell
up: 25
---

# Plasma membrane structure and fluid mosaic model

### [[Plasma Membrane]] Structure Overview
The plasma membrane (or [[cell membrane]]) is a highly selective and dynamic biological barrier that separates the internal cellular environment from the extracellular space. It is metabolically active and fundamentally composed of a lipid bilayer interspersed with membrane proteins and a small proportion of [[carbohydrates]].

### The Fluid Mosaic Model
The most widely accepted theory of membrane structure is the Fluid Mosaic Model, proposed by Singer and Nicolson in 1972. 
*   **Fluidity:** The [[phospholipids]] and membrane proteins exist in a dynamic, fluid state and can move laterally within their layer, allowing the membrane to remain flexible. 
*   **Mosaic Pattern:** Various [[Protein|proteins]] are scattered and embedded irregularly within the lipid bilayer, creating a mosaic-like visual arrangement.
*   **Asymmetry:** The inner (cytosolic) and outer (extracellular) leaflets of the membrane possess distinctly different lipid and protein compositions.

> [!warning] Diagram Alert
> fluid mosaic model of the plasma membrane showing the phospholipid bilayer integral proteins peripheral proteins cholesterol and carbohydrate chains

### Lipid Components of the Plasma Membrane
The lipid portion provides the essential structural framework and accounts for the semi-permeable nature of the membrane. The main classes of membrane lipids include:
1.  **Phospholipids**: These are the most abundant membrane lipids and are[[Water#Amphipathic Molecules|amphipathic molecules]]] possessing a hydrophilic (polar) head and a hydrophobic (nonpolar) tail. They spontaneously arrange themselves into a lipid bilayer with the polar heads facing the aqueous environments (inside and outside the cell) and the hydrophobic tails buried away in the core.
2.  **[[Cholesterol]]**: Found primarily in animal cell membranes, this sterol alters and regulates membrane fluidity. It is oriented with its hydrophilic head interacting with the aqueous medium and its rigid hydrophobic rings buried within the membrane core.
3.  **[[Glycolipids]]**: Found exclusively in the outer leaflet of the membrane, participating in cellular recognition and forming part of the glycocalyx.

### Protein Components of the Plasma Membrane
Membrane proteins execute the specific functional and metabolic tasks of the membrane, serving as transporters, ion channels, and hormone receptors.
*   **Integral proteins (Intrinsic / Transmembrane proteins):** These are deeply embedded in the lipid bilayer and are anchored by strong hydrophobic interactions. Many span the entire width of the membrane (transmembrane proteins) and create functional pores or receptors.
*   **Peripheral proteins (Extrinsic proteins):** These are loosely attached to the inner or outer surface of the membrane via ionic interactions or hydrogen bonds. They can easily be dissociated from the membrane without disrupting the integrity of the lipid bilayer.

### Carbohydrates of the Plasma Membrane
Carbohydrates make up approximately 5% of the membrane's weight and are primarily conjugated to proteins ([[glycoproteins]]) or lipids (glycolipids).
*   They are exclusively localized to the external surface of the plasma membrane, forming a loose, protective carbohydrate coat known as the glycocalyx.
*   *Function:* They play crucial roles in cellular recognition, cell-to-cell communication, and providing specific antigenic determinants (such as [[blood group antigens]]).

### Membrane Dynamics and Fluidity
The plasma membrane is highly dynamic, allowing lipids and proteins to undergo continual movement.
*   **Lateral Diffusion:** Both lipids and proteins can rapidly move side-to-side within the same leaflet of the bilayer.
*   **Transverse Diffusion (Flip-Flop):** Movement of lipids from one leaflet to the other is thermodynamically restricted and very slow, while for proteins it is practically nonexistent. 

*Mnemonic for enzymes facilitating flip-flop lipid movement:*
**F**lippases move lipids **F**orward (Inward to the cytosolic leaflet).
**F**loppases move lipids **F**ar Out (Outward to the extracellular leaflet).

#### Factors Regulating Membrane Fluidity
| Factor | Effect on Fluidity |
| :--- | :--- |
| **Cholesterol Content** | At temperatures below the melting temperature ($T_m$), cholesterol *increases* fluidity by preventing the tight packing of lipids. At temperatures above $T_m$, it restricts movement and *decreases* fluidity. |
| **[[Lipids\|Fatty Acid]] Saturation** | A higher proportion of [[Lipid Chemistry\|polyunsaturated fatty acids]] (PUFAs) increases membrane fluidity due to the "kinks" created by *cis* double bonds, which prevent tight packing. |

### Specialized Membrane Microdomains
#### 1. Lipid Rafts
These are specialized, dynamically assembling microdomains located in the exoplasmic leaflet of the membrane that are highly enriched in cholesterol and [[sphingolipids]].
*   *Function:* They play critical roles in signal transduction, endocytosis, and binding of viral pathogens to the cell surface.

#### 2. [[Caveolae]]
These are flask-shaped indentations or invaginations of the plasma membrane formed from lipid rafts. They contain the structural protein caveolin.
*   *Function:* They are involved in receptor-mediated transcytosis (e.g., IgA transport), signal transduction (e.g., insulin receptor signaling), and the cellular uptake of cholesterol-containing lipoproteins.

### Clinical Significance: Membrane Fluidity in Disease
Alterations in normal membrane composition and fluidity can have profound pathophysiological consequences:
*   **Spur Cell Anemia and Severe Liver Disease:** In conditions like alcoholic cirrhosis, the cholesterol content of the [[ABO Blood Group System|erythrocyte membrane]] abnormally increases by 25% to 65%. This elevated cholesterol significantly decreases the fluidity of the plasma membrane, leading to a rigid, spiny cellular shape (spur cells). Due to their loss of flexibility, these erythrocytes are prematurely destroyed as they attempt to pass through the capillaries of the spleen.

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
