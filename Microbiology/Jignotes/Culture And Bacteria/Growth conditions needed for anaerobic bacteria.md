---
status: pending
tags: []
subject: Microbiology
topic: Culture And Bacteria
up: 56
---

# Growth conditions needed for anaerobic bacteria

### Methods of Creating Anaerobiosis

*Mnemonic to remember the methods: **V-DCAR*** 
(Anaerobes drive a **V-DCAR** in the dark)
*   **V** - Vacuum production
*   **D** - Displacement of oxygen
*   **C** - Combustion of oxygen (Displacement and combustion)
*   **A** - Absorption of oxygen (Chemical or Biological)
*   **R** - Reducing agents

#### 1. Production of Vacuum
*   This method is attempted by incubating bacterial cultures inside a vacuum desiccator.
*   It proved to be an unsatisfactory method, is largely ineffective, and is rarely used in modern microbiology laboratories.

#### 2. Displacement of Oxygen
*   This involves the physical displacement of oxygen by purging the incubation environment with inert gases.
*   Commonly used gases include hydrogen, nitrogen, or carbon dioxide.

#### 3. Displacement and Combustion of Oxygen
*   This principle is famously utilized in the **McIntosh and Filde's anaerobic jar**, which is a highly reliable equipment for obtaining strict anaerobiosis.
*   **Equipment design**: It consists of a stout glass or metal jar with a tightly clamped metal lid. The lid has an inlet tube, an outlet tube, and electrical terminals.
*   **Procedure**:
    1.  Inoculated culture plates are placed inside the anaerobic jar along with an anaerobic indicator.
    2.  The air inside is evacuated via a vacuum pump (Displacement phase).
    3.  Hydrogen gas is passed through the inlet tube until the internal pressure equals normal atmospheric pressure.
    4.  A catalyst (usually alumina pellets coated with palladium) is heated via the electrical terminals. The catalyst facilitates the combination of hydrogen and residual oxygen to form water (Combustion phase). 
    *Note: Modern "room temperature catalysts" are now available that do not require electrical heating.*
*   > [!warning] Diagram Alert
> schematic diagram of mcintosh and fildes anaerobic jar showing the catalyst, valves, and indicator placement

#### 4. Absorption of Oxygen by Chemical or Biological Methods

##### Chemical Methods
*   **Alkaline pyrogallol**: A chemical agent that directly absorbs oxygen from the immediate environment.
*   **GasPak system**:
    *   Currently the most widely used and simplest method for anaerobiosis, ideal for routine laboratory use.
    *   It utilizes a commercially available sachet containing [[sodium bicarbonate]], sodium borohydride, and citric acid (often with cobalt chloride).
    *   When water is added to the sachet, chemical reactions generate hydrogen gas and carbon dioxide gas.
    *   The generated hydrogen combines with free oxygen in the presence of a palladium catalyst to form water, thus depleting oxygen from the jar.
    *   > [!warning] Diagram Alert
> gas-pak anaerobic system setup showing the sachet, petri dishes, and catalyst inside the sealed jar

##### Biological Methods
*   This involves incubating aerobic bacteria (like the obligate aerobe *[[Pseudomonas aeruginosa]]*) along with the anaerobic bacteria specimen inside a sealed space.
*   The aerobic organism actively consumes the available oxygen, hypothetically creating a low-oxygen environment for the anaerobe.
*   *Note*: This method is slow, largely ineffective, and not recommended for standard diagnostic use.

#### 5. By Using Reducing Agents
*   Oxygen dissolved in liquid culture media can be chemically reduced by incorporating specific reducing agents into the medium formulation.
*   Common reducing agents include [[glucose]], thioglycollate, cooked meat pieces, [[cysteine]], and [[Vitamin C|ascorbic acid]].

**Key Anaerobic Media Utilizing Reducing Agents:**
1.  **Thioglycollate broth**: Contains standard nutrient broth enriched with 1% thioglycollate.
2.  **Robertson's cooked meat broth** (or **Cooked meat broth** / **RCM medium**):
    *   Contains nutrient broth and fat-free minced cooked meat of ox heart or beef heart.
    *   **Mechanism of action**:
        *   [[Unsaturated fatty acids]] present in the meat utilize oxygen for autooxidation, a reaction catalyzed by haematin in the meat.
        *   [[Glutathione]] and cysteine (both reducing agents present in meat) also consume oxygen.
        *   Sulphydryl compounds from the cysteine contribute to a significantly lowered oxidation-reduction potential (redox potential).
    *   **Pre-inoculation step**: The medium must be boiled in a water bath at 80Â°C for 30 minutes to drive off dissolved oxygen before use.
    *   **Growth Interpretation**:
        *   Saccharolytic anaerobes (e.g., *[[Clostridium perfringens]]*, *[[Clostridium difficile]]*) turn the meat pieces pink.
        *   Proteolytic anaerobes (e.g., *[[Clostridium tetani]]*) turn the meat black and produce a foul, putrid odor.

#### 6. Advanced Supplementary Methods
*   **Anaerobic Glove Box** (or **Anaerobic Chamber**): A self-contained anaerobic incubation system fitted with airtight rubber gloves. It provides a completely oxygen-free environment for processing clinical specimens and incubating culture media without any ambient exposure. It contains a catalyst, desiccant, and a specialized gas mixture (hydrogen gas, carbon dioxide gas, and nitrogen gas).
*   > [!warning] Diagram Alert
> anaerobic glove box chamber showing the hand insertion ports and internal workspace
*   **Prereduced, Anaerobically Sterilized media** (**PRAS media**): Specialized culture media prepared entirely under oxygen-free conditions from initial sterilization all the way to packaging in sealed foil.

### Indicators of Anaerobiosis
To confirm that an oxygen-free environment has been successfully created inside a jar or chamber, specific indicators must be monitored.

| Indicator Type | Method or Substance | Appearance in Anaerobic Conditions | Appearance in Aerobic Conditions |
| :--- | :--- | :--- | :--- |
| **Chemical indicator** | Reduced methylene blue | Colorless | Blue |
| **Biological indicator** | Plated *Pseudomonas aeruginosa* | No growth (Strict aerobe dies without oxygen) | Growth present |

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
