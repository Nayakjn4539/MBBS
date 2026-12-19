---
status: pending
tags: []
subject: Microbiology
topic: Morphology Of Bacteria
up: 40
---

# Flagella

Flagella are thread-like, long, and unbranched appendages extending from the bacterial cell surface, primarily functioning as the organ of locomotion. 

#### Chemical Nature and Antigenicity
*   **Composition**: Flagella are composed of a specialized [[Protein|protein]] known as flagellin, which is chemically and structurally similar to [[myosin]].
*   **Antigenicity**: The flagellin protein is highly antigenic and is uniquely identified as the H antigen (flagellar antigen).
*   **Energy Source**: The movement of the flagellum acts like a propeller and is actively driven by a proton pump or [[proton motive force]].

#### Structure and Parts
A single bacterial flagellum is typically 5-20 Âµm in length and approximately 0.02 Âµm in thickness. Under an [[electron microscope]], it reveals three distinct structural components:
1.  **Filament**: The longest, outermost portion of the flagellum. It is a hollow, rigid cylinder made entirely of the flagellin protein.
2.  **Hook**: A short, curved, and flexible segment that physically links the filament to the basal body.
3.  **Basal body**: The most complex part, completely embedded within the cell envelope. It acts as the motor and consists of a central rod attached to a series of rings:
    *   *Gram-negative bacteria*: Possess two pairs of rings (four in total). The outer rings (L and P rings) attach to the outer membrane and peptidoglycan, while the inner rings (S and M rings) attach to the cytoplasmic membrane.
    *   *Gram-positive bacteria*: Possess only one pair of rings (the inner rings), as the outer L and P rings are absent.

> [!warning] Diagram Alert
> structure of a bacterial flagellum showing the filament hook and basal body with its respective rings in gram positive and gram negative cell walls

#### Arrangement Types
Depending on the number and distribution of flagella, bacteria are classified into several morphological types:

| **Arrangement Type** | **Description** | **Examples** |
| :--- | :--- | :--- |
| **Monotrichous** | A single flagellum located at one pole of the cell. | *[[Vibrio cholerae]]*, *[[Pseudomonas aeruginosa]]* |
| **Lophotrichous** | A tuft or cluster of flagella located at one pole. | *[[Helicobacter pylori]]* |
| **Amphitrichous** | A single flagellum or a tuft of flagella at both the poles. | *Alcaligenes faecalis*, *Spirillum* |
| **Peritrichous** | Multiple flagella distributed all over the bacterial surface. | *[[Escherichia coli]]*, *Salmonella Typhi* |
| **Atrichous** | Absence of flagella (non-motile). | *[[Shigella]]*, *[[Klebsiella]]* |

*Mnemonic to remember non-motile (Atrichous) bacteria:* 
**SKY** is still (non-motile).
**S** - *Shigella*
**K** - *Klebsiella*
**Y** - *[[Yersinia pestis]]* (Note: *Y. enterocolitica* is motile at 22Â°C but non-motile at 37Â°C)

#### Functions
*   **Motility**: Facilitates chemotactic movement towards nutrients and away from toxic chemicals.
*   **Virulence Factor**: The ability to swim allows pathogens to penetrate mucosal layers (e.g., *Helicobacter pylori* colonizing the gastric mucosa) and evade host defenses. 
*   **Adherence**: Along with fimbriae, flagella can assist in initial bacterial attachment to host tissues.

#### Demonstration Techniques
Because flagella are extremely thin (0.02 Âµm), they are beyond the resolution limit of standard light microscopes. They are demonstrated using the following methods:

**1. Direct Methods:**
*   **Electron microscopy**: Provides the most detailed view of the ultrastructure.
*   **Dark ground illumination / Phase contrast microscopy**: Can visualize motility directly in living cells.
*   **Special staining techniques**: Employs tannic acid as a mordant to artificially precipitate and increase the thickness of the flagellum before staining. Examples include **Leifson's method** and **Ryu's method**.

**2. Indirect Methods (Demonstrating Motility):**
*   **[[Hanging drop preparation]]**: A wet mount technique used to observe active bacterial motility.
*   **Semisolid medium**: Inoculation in media like mannitol motility medium reveals diffuse, spreading growth away from the stab line.
*   **Craigie tube method**: Used to isolate motile strains from a mixture.
*   **Swarming motility**: Observed as a spreading wave-like growth on solid agar, characteristic of *[[Gram Negative Bacilli infections#Proteus species|Proteus species]]*.

#### Clinical Significance
*   **Serotyping**: Detection of the H antigen is vital in diagnostic laboratories for identifying and typing bacteria. A classic example is the **Widal test**, which detects antibodies against the H antigen of *Salmonella Typhi* for the diagnosis of [[enteric fever]].
*   **Immune Target**: Because the H antigen is highly immunogenic, it induces specific humoral immune responses in the host, aiding in systemic clearance and forming the basis for certain vaccine antigens.

#### Exceptions and Special Cases
*   **Cocci**: Almost all pathogenic *Cocci* (e.g., *Staphylococcus*, *Streptococcus*) are **atrichous** (they lack flagella and are entirely non-motile).
*   **Spirochetes**: Bacteria like *[[Treponema pallidum]]* lack external flagella. Instead, they possess internal endoflagella (or axial filaments) located in the periplasmic space, conferring a unique corkscrew-like motility.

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
