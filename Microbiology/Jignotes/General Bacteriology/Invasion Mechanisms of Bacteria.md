---
status: pending
tags: []
subject: Microbiology
topic: General Bacteriology
up: 107
---

# Invasion Mechanisms of Bacteria

### Mechanisms of Bacterial Invasion

Bacterial invasion is a critical step in microbial pathogenicity, allowing organisms to bypass host barriers, disseminate through tissues, and establish an [[Hospital Infection Control|infection]]. The ability of a pathogen to spread within host tissues after initial colonization relies on a complex interplay of [[Bacillus Anthracis#Virulence Factors|virulence factors]], tissue-degrading enzymes, and specialized cellular mechanisms.

#### Enzymatic Degradation of Host Tissues
Bacteria actively secrete enzymes that break down the extracellular matrix, cellular cements, and protective barriers, facilitating deep tissue penetration.

*   **Hyaluronidase**: Often termed the "spreading factor," this enzyme breaks down [[hyaluronic acid]], a key component of connective tissue, allowing bacteria like *Streptococcus* to spread rapidly through tissue planes.
*   **Kinases** (e.g., Streptokinase, Staphylokinase): These enzymes dissolve fibrin clots created by the host's immune system to wall off infections, thereby permitting the spread of bacteria.
*   **Coagulase**: Produced by *Staphylococcus aureus*, it causes the deposition of [[Coagulation Cascade)|fibrin]] around the bacteria, creating a shield that prevents [[Phagocytosis\|phagocytosis]].
*   **Proteases** (e.g., IgA protease): Specifically cleaves [[IgA]] (IgA) on mucosal surfaces, neutralizing local immunity and allowing mucosal invasion (commonly utilized by *Haemophilus influenzae*, *Neisseria gonorrhoeae*, and *Streptococcus pneumoniae*).

| Enzyme | Producing Organism (Examples) | Action / Role in Invasion |
| :--- | :--- | :--- |
| **Hyaluronidase** | *Streptococcus pyogenes* | Breaks down connective tissue matrix |
| **Kinases** | *Streptococcus*, *Staphylococcus* | Dissolves protective fibrin clots |
| **Coagulase** | *Staphylococcus aureus* | Forms a fibrin shield to resist phagocytes |
| **IgA protease** | *Haemophilus influenzae* | Cleaves mucosal antibodies to facilitate adherence/invasion |

#### Cellular Invasion and Intracellular Survival
Many pathogens evade the host's immune system by invading and residing directly inside host cells (e.g., [[macrophages]] and [[Simple diffusion|epithelial cells]]). 

**Intracellular Pathogens**
Organisms are classified based on their dependence on the intracellular environment:
1.  **Obligate intracellular organisms**: Must reside inside host cells to replicate (e.g., *Mycobacterium leprae*, *Rickettsia*, *Chlamydia*, *Coxiella burnetii*).
2.  **Facultative intracellular organisms**: Can grow extracellularly but utilize intracellular survival to evade host defenses and disseminate.

> **Mnemonic for Facultative Intracellular Bacteria:**
> **S**ome **B**ugs **L**ike **L**iving **N**ear **N**ice **Y**ellow **M**acrophages!
> *   **S** - *Salmonella Typhi*
> *   **B** - *Brucella*
> *   **L** - *Legionella*
> *   **L** - *Listeria*
> *   **N** - *Nocardia*
> *   **N** - *Neisseria meningitidis*
> *   **Y** - *Yersinia*
> *   **M** - *Mycobacterium tuberculosis*

**Mechanisms to Survive Phagocytosis**
If ingested by a phagocyte, bacteria utilize several strategies to survive:
*   **Interference with Oxidative Burst**: Bacteria produce enzymes to neutralize lethal oxygen radicals. *Staphylococcus aureus* produces **[[catalase]]** to break down [[Hydrogen Peroxide as Disinfectant|hydrogen peroxide]], while *Listeria monocytogenes* produces **[[superoxide dismutase]]** to neutralize oxygen radicals.
*   **Inhibition of Phagosome-Lysosome Fusion**: Prevents exposure to hydrolytic enzymes (e.g., *Mycobacterium tuberculosis*, *Toxoplasma gondii*).
*   **Escape from the Phagosome**: Organisms like *Listeria monocytogenes* elaborate a membrane-damaging toxin called **listeriolysin O** to escape the phagocytic vacuole and enter the nutrient-rich [[cytosol]].

#### Cell-to-Cell Spread (Actin-based Motility)
Certain bacteria bypass the extracellular environment entirely to avoid antibodies and complement. 
*   Once free in the cytosol, bacteria like *Listeria monocytogenes* and *Shigella* induce the reorganization of cellular actin filaments.
*   These filaments adhere to the bacteria, creating a propulsive **"comet tail"** that pushes the organism through the cytoplasm into adjacent cells via pseudopods.
*   Neighboring cells subsequently engulf the protrusion, and bacterium-produced [[phospholipases]] mediate the breakdown of the double-membrane, continuing the cycle.

> [!warning] Diagram Alert
> mechanism of actin-based motility and cell-to-cell spread by Listeria monocytogenes escaping the phagolysosome and forming actin comet tails

#### Specialized Bacterial Secretory Systems
Bacterial secretory systems represent highly specialized, syringe-like mechanisms used to translocate effector molecules (toxins or enzymes) directly across the bacterial membrane into the host cell.
*   **Type III secretion system (T3SS)**: Functions as a "molecular syringe." For instance, *Yersinia pestis* uses its T3SS to inject **Yop proteins** directly into host cells. These effector proteins paralyze host phagocytes and prevent further phagocytosis, allowing the bacteria to multiply unchecked in lymphoid tissues.

#### Genetic Control of Invasion: Pathogenicity Islands
Many of the genes required for invasion are grouped together on the bacterial chromosome within large genomic regions called **Pathogenicity Islands (PAIs)**.
*   These islands encode numerous virulence factors, including adhesins, secretion systems, toxins, and invasins.
*   PAIs can be turned on simultaneously by a single environmental stimulus (e.g., the temperature of the human gut).
*   They can be transferred entirely between bacteria via horizontal gene transfer, turning a non-invasive bacterium into a virulent pathogen. Notable examples are found in *Salmonella*, *Shigella*, and *Helicobacter*.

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
