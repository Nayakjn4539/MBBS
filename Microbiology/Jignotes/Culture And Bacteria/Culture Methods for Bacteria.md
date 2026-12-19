---
status: pending
tags: []
subject: Microbiology
topic: Culture And Bacteria
up: 55
---

# Culture Methods for Bacteria

Bacteriological culture methods are utilized in the clinical laboratory to isolate bacteria from clinical specimens, identify causative agents, perform biochemical tests, and determine antimicrobial susceptibility. The inoculation of these specimens is usually carried out using a bacteriological loop (for spreading and streaking) or a straight wire (for stabbing), which are made of platinum wire or nichrome wire and are sterilized by flaming until red hot.

### 1. Streak Culture (Surface Plating)
*   **Principle**: This is the routine method employed for the isolation of bacteria in pure culture to obtain individual, well-separated bacterial colonies.
*   **Procedure**: 
    *   A loopful of the specimen is smeared onto the surface of a dried solid culture plate near the peripheral area to form the primary inoculum.
    *   The inoculum is spread thinly over the plate by streaking the loop in parallel lines.
    *   The loop is flamed and cooled between different sets of streaks to progressively dilute the bacterial load.
*   **Interpretation**: Confluent bacterial growth occurs at the site of the primary inoculum, while well-separated isolated colonies are obtained on the final streaks.

> [!warning] Diagram Alert
> schematic representation of a streak plate showing the primary inoculum and progressively isolated bacterial colonies

### 2. Lawn Culture (Carpet Culture)
*   **Principle**: Provides a uniform, confluent layer of bacterial growth over the entire surface of a solid culture medium.
*   **Procedure**: The surface of the agar plate is either flooded with a liquid culture (with excess drained out) or evenly inoculated using a sterile cotton swab streaked across the entire surface.
*   **Clinical Applications**:
    *   Performing antimicrobial susceptibility testing (e.g., disk diffusion method).
    *   Carrying out bacteriophage typing.
    *   Producing a large amount of bacterial growth for the preparation of bacterial vaccines and bacterial antigens.

### 3. Stroke Culture
*   **Principle**: Utilized to provide a pure growth of bacteria for diagnostic testing.
*   **Procedure**: Carried out on agar slopes or agar slants by streaking a straight wire in a zigzag fashion across the slanted surface.
*   **Clinical Applications**: Ideal for maintaining isolates and carrying out specific diagnostic tests, such as the citrate utilization test or [[Biochemical Tests for bacterial Identification#Urease Test|urease test]].

> [!warning] Diagram Alert
> drawing of a stroke culture in a test tube showing a zigzag streak pattern on an agar slant

### 4. Stab Culture
*   **Procedure**: Performed by stabbing a semisolid agar butt directly down the center with a charged straight wire.
*   **Clinical Applications**:
    *   Demonstrating bacterial motility.
    *   Demonstrating gelatin liquefaction (e.g., utilizing a gelatin stab culture).
    *   Assessing metabolic oxygen requirements or performing deep biochemical tests like the triple sugar iron test.
    *   Maintaining stock cultures of bacteria for long-term storage.

### 5. Pour-Plate Culture
*   **Principle**: A quantitative culture method primarily used to estimate the viable bacterial count (e.g., determining the colony forming units per mL in urine samples or liquid broths).
*   **Procedure**:
    *   Serial dilutions of the specimen are prepared. 
    *   A known volume (e.g., 1.0 mL) of the dilution is mixed with warm, molten agar and poured into sterile Petri dishes.
*   **Interpretation**: After incubation, colonies grow both on the surface (circular shape) and trapped within the medium (lenticular colonies). The colonies are counted and multiplied by the dilution factor to estimate the viable count.

### 6. Spread-Plate Method
*   **Principle**: Another quantitative method for estimating the viable bacterial count.
*   **Procedure**: Following serial dilution, a known volume of the sample is pipetted onto the surface of a solid agar plate and spread evenly using a sterile glass spreader to obtain a uniform lawn culture. 

### 7. Liquid Culture
*   **Procedure**: Inoculated by touching a charged bacteriological loop to the inside of the tube and washing it into the fluid.
*   **Interpretation**: Growth is indicated by turbidity, which may manifest as a surface pellicle, uniform turbidity, or a granular deposit.
*   **Disadvantages**: 
    *   Liquid cultures do not provide a pure culture from a mixed clinical inoculum.
    *   Direct identification of bacteria from the fluid is not typically possible without subsequent subculturing onto solid media.

### Summary of Bacterial Culture Methods

| **Culture Method** | **Media State** | **Primary Clinical Application** |
| :--- | :--- | :--- |
| **Streak culture** | Solid plate | Isolation of single bacterial colonies to obtain a pure culture |
| **Lawn culture** | Solid plate | Antimicrobial susceptibility testing, bacteriophage typing |
| **Stroke culture** | Solid slant | Pure growth for biochemical tests (e.g., citrate utilization test) |
| **Stab culture** | Semisolid butt | Demonstrating bacterial motility, maintaining stock cultures |
| **Pour-plate method** | Molten agar | Quantitative estimation of viable bacterial count (surface & subsurface) |
| **Spread-plate method** | Solid plate | Quantitative estimation of viable bacterial count (surface only) |
| **Liquid culture** | Liquid broth | Rapid enrichment, blood cultures; growth indicated by turbidity |

### Mnemonic for Culture Methods
**S**ome **P**eople **S**imply **L**ove **S**tudying **S**ome **L**iquids!
*   **S**treak culture
*   **P**our plate
*   **S**pread plate
*   **L**awn culture
*   **S**troke culture
*   **S**tab culture
*   **L**iquid culture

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
