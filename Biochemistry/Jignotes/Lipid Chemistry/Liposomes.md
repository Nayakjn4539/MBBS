---
status: pending
tags: []
subject: Biochemistry
topic: Lipid Chemistry
up: 230
---

# Liposomes

### Structure and Formation of Liposomes
Liposomes are artificially formed microscopic spherical vesicles bounded by a lipid bilayer. They are created when an amphipathic lipid, such as a phospholipid, is suspended in an aqueous medium and subjected to sonication (agitation by high-frequency sound waves). This process forces the lipids to assemble into spheres of lipid bilayers that enclose a portion of the surrounding aqueous medium within their central compartment. Depending on the specific conditions of their preparation, liposomes can be formed as either unilamellar or multilamellar structures. 

> [!warning] Diagram Alert
> Cross-sectional structure of a liposome showing the outer lipid bilayer with hydrophilic heads facing the aqueous exterior and interior, and hydrophobic tails facing each other, enclosing an aqueous cavity

### Physical Properties
*   **Stability and Self-Sealing:** The lipid bilayer of a liposome is remarkably stable, held together by the hydrophobic forces among the hydrocarbon chains and the ionic interactions of the polar head groups with the surrounding water. Due to these noncovalent interactions, the lipid bilayers will spontaneously self-seal if they are disrupted.
*   **Selective Permeability:** The membrane is essentially impermeable to large nonlipid molecules (such as [[carbohydrates]]) and charged inorganic ions, but it freely permits the passage of neutral hydrophobic molecules.
*   **Solute Trapping:** During the formation of liposomes, nonpermeable solutes present in the surrounding environment can be intentionally trapped within the internal aqueous compartment.

### Clinical and Therapeutic Applications
Because of their biocompatibility (often prepared from purified [[phospholipids]]) and biodegradability, liposomes serve as excellent delivery vehicles in medicine. 

*   **Targeted Drug Delivery:** Liposomes act as carriers for drugs in the systemic circulation, allowing for targeted delivery to specific organs in treatments like cancer chemotherapy, antimicrobial therapy, and vaccines. They can be engineered with specific proteins to bind to specific cellular membrane receptors, facilitating cellular uptake via membrane fusion or [[endocytosis]].
*   **Prolonged Drug Efficacy:** For pharmacological agents that are metabolized very rapidly, incorporation into liposomes permits a slow, sustained release over a longer time period, significantly increasing their therapeutic effectiveness.
*   **[[Gene therapy and application of genetics in medicine|Gene Therapy]]:** Liposomes (particularly cationic variants) serve as non-viral vectors to introduce [[nucleic acids]] and genes into cells, such as vascular cells, for gene therapy. 
*   **Transdermal Delivery:** They are heavily utilized as carriers for the topical and transdermal delivery of dermatologic drugs and cosmetics.
*   **Blood Substitutes:** Liposomes encapsulating concentrated [[hemoglobin]] have been tested as a viable transfusion alternative in place of red blood cells.
*   **Enzyme Replacement Therapy:** This technique is being actively explored as a vehicle for delivering deficient enzymes directly to affected tissues.
*   **Research Tools:** Because they share a similar structure and properties with native [[Cell Membrane|cell membranes]], liposomes serve as vital research tools to study the characteristics, permeability, and dynamics of biological membranes.

### Drug Encapsulation Modalities

| Drug Type | Encapsulation Site | Examples |
| :--- | :--- | :--- |
| **Hydrophilic Compounds** | Aqueous interior (central compartment) | Water-soluble antibiotics, nucleic acids, hemoglobin |
| **Hydrophobic Compounds** | Lipid bilayer membrane | Lipophilic antineoplastic agents, [[Vitamins (Fat Soluble - A, D, E, K)\|fat-soluble vitamins]] |

### Mnemonic for Liposome Applications
To easily remember the major medical uses of liposomes, remember the acronym **VECTORS**:
*   **V**accines
*   **E**nzyme replacement therapy
*   **C**osmetics and transdermal delivery
*   **T**argeted drug delivery (e.g., cancer chemotherapy)
*   **O**xygen transport (Hemoglobin-vesicles)
*   **R**esearch tool for cell membranes
*   **S**trings of DNA/RNA (Gene therapy)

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
