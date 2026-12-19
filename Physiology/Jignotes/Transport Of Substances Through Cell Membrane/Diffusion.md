---
status: pending
tags: []
subject: Physiology
topic: Transport Of Substances Through Cell Membrane
up: 51
---


# Diffusion Across the [[Cell Membrane]]

Diffusion is a fundamental form of passive transport characterized by the continuous, random kinetic movement of molecules or ions in liquids and gases. It requires no direct expenditure of cellular [[Adenosine Triphosphate|ATP]], as the energy is derived strictly from the normal kinetic motion of matter. Molecules move down their electrochemical gradient from an area of higher concentration to an area of lower concentration until equilibrium is reached.

## Types of Diffusion

The transport of substances via diffusion is broadly classified into two major subtypes based on the mechanism of crossing the lipid bilayer:

### 1. [[Simple Diffusion]]
In simple diffusion, molecules move directly through the cell membrane without binding to any carrier protein. The rate of simple diffusion is directly and linearly proportional to the concentration of the diffusing substance. It occurs via two primary routes:

*   **Through the Lipid Bilayer**: Highly lipid-soluble substances can dissolve directly into the hydrophobic core of the membrane and diffuse across. 
    *   *Examples:* Oxygen ($O_2$), carbon dioxide ($CO_2$), nitrogen, alcohol, and [[steroid hormones]].
*   **Through Protein Channels or Pores**: Water-soluble substances and ions that cannot dissolve in lipids pass through watery channels formed by integral transmembrane proteins.
    *   *Examples:* Water diffuses rapidly through specialized pores called [[aquaporins]]. Small ions like $Na^+$, $K^+$, and $Cl^-$ move through specific ion channels.

### 2. [[Facilitated Diffusion]]
Also known as carrier-mediated diffusion, this process requires the interaction of a diffusing molecule with a specific transmembrane carrier protein. 

*   **Mechanism**: The transported molecule binds to a specific receptor site on the carrier protein. This triggers a conformational change in the protein, opening the channel to the opposite side of the membrane and releasing the molecule.
*   **Saturation Kinetics ($V_{max}$)**: Unlike simple diffusion, the rate of facilitated diffusion cannot increase infinitely. As the concentration of the substance increases, the transport rate approaches a maximum limit called $V_{max}$. This occurs because there is a limited number of carrier proteins, and the conformational change takes a finite fraction of a second.
*   *Examples:* Transport of [[glucose]] (via GLUT transporters) and most [[amino acids]].

> [!warning] Diagram Alert
> A line graph comparing Simple Diffusion and Facilitated Diffusion. The X-axis represents the Concentration of substance, and the Y-axis represents the Rate of diffusion. The line for Simple Diffusion is straight and continuous, while the line for Facilitated Diffusion curves and plateaus at a level labeled Vmax.

---

## Factors Affecting the Net Rate of Diffusion

The overall or net rate at which a substance diffuses across the cell membrane is determined by several physical and chemical factors. 

> **Mnemonic:** **T**all **C**ells **S**ecrete **P**roteins **L**ike **M**agic **E**nzymes!
> *   **T**emperature
> *   **C**oncentration gradient
> *   **S**urface area
> *   **P**ressure difference
> *   **L**ipid solubility
> *   **M**olecular weight
> *   **E**lectrical gradient

### 1. Concentration Gradient ($C_o - C_i$)
The net rate of diffusion into a cell is directly proportional to the difference between the concentration on the outside ($C_o$) and the concentration on the inside ($C_i$). Molecules naturally move from a region of high concentration to one of low concentration.

### 2. Electrical Potential Difference (Electrical Gradient)
If an electrical potential is applied across the membrane, it alters the movement of ions due to their electrical charges. 
*   A negative charge inside the cell will attract positively charged ions (cations) inward and repel negatively charged ions (anions) outward. 
*   The exact balance point where the electrical gradient exactly opposes the concentration gradient is calculated using the Nernst equation.

### 3. Pressure Difference
Pressure represents the sum of the forces of the different molecules striking a unit surface area. A higher pressure on one side of the membrane means that a larger number of molecules strike the membrane per second, resulting in a net movement from the high-pressure side to the low-pressure side. 

### 4. Lipid Solubility
The rate of simple diffusion through the lipid bilayer is directly proportional to the lipid solubility of the substance. Highly lipid-soluble molecules (e.g., $O_2$, $CO_2$) diffuse almost as rapidly as if the membrane were entirely absent.

### 5. Molecular Weight and Size
The rate of diffusion is inversely proportional to the square root of the molecular weight of the substance. Smaller molecules agitate more rapidly and bounce through the membrane pores faster than larger, bulkier molecules.

### 6. Membrane Surface Area
The larger the total surface area of the membrane available for diffusion, the higher the net rate of transport (e.g., [[microvilli]] in the small intestine tremendously increase surface area for diffusion).

### 7. Membrane Thickness
The rate of diffusion is inversely proportional to the thickness of the membrane. Edema or fibrotic thickening increases the diffusion distance, thereby significantly slowing down gas or nutrient exchange.

### 8. Temperature
Increased temperature increases the kinetic motion (thermal agitation) of molecules, resulting in an increased rate of diffusion. 

---

## Dynamics of Protein Channels

When diffusion occurs via protein channels, the transport is highly regulated and not just a simple "open hole." These channels exhibit two highly specialized characteristics:

### A. Selective Permeability
Many protein channels are highly selective for the transport of one or more specific ions or molecules. This selectivity results from:
*   **Shape and Diameter**: Only ions of a specific size can enter.
*   **Electrical Charges**: The internal lining of the channel dictates what can pass. For example, a strongly negatively charged inner surface will strongly attract dehydrated sodium ions into the channel, making it a selective sodium channel.

### B. Gating of Protein Channels
Gating provides a means of controlling ion permeability. The gates are extensions of the transport protein molecule, which can close or open the pore by conformational changes.

1.  **Voltage Gating**: The molecular conformation of the gate responds to the electrical potential across the cell membrane. 
    *   *Example:* The voltage-gated sodium channels and voltage-gated potassium channels that are essential for generating and propagating [[Action Potential|action potentials]] in nerve and muscle cells.
2.  **Chemical Gating (Ligand Gating)**: The protein channel opens or closes when a specific chemical substance (a ligand) binds to the receptor site on the protein.
    *   *Example:* The binding of the neurotransmitter [[acetylcholine]] to [[nicotinic receptors]] on the motor end plate opens a pore that allows the influx of sodium, initiating muscle contraction.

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
