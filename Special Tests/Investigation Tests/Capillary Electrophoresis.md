---
status: pending
tags: []
subject:
topic:
up: 1
Date: 2026-06-30
Time: 00:22
video link:
---
# Capillary Electrophoresis (CE)

Capillary [[Biochemistry/Jignotes/Plasma Proteins/Electrophoresis]] (CE) is a highly efficient and rapid analytical technique used to separate charged and neutral molecules based on their mobility in an electric field. It combines the principles of traditional electrophoresis with the ultra-thin environment of a capillary tube, offering superior resolution and speed for clinical, genetic, and toxicological analyses.

### Instrumentation and Setup
The standard CE setup consists of several core components:
- **Capillary Tube:** A long, narrow fused-silica capillary with a bore diameter of 50 to 100 microns and a length of 70 to 200 cm.
- **Power Supply:** A high-voltage power supply capable of generating up to 25,000 volts.
- **Buffer Reservoirs:** Two reservoirs (anode and cathode) that contain the electrolyte buffer and the ends of the capillary.
- **Detectors:** Highly sensitive detectors monitor the analytes as they elute. Common types include ultraviolet (UV) light, laser-induced fluorescence, Raman spectroscopy, electrochemical detection, and mass spectrometry (MS).

![](https://eureka.patsnap.com/blog/wp-content/uploads/2025/04/8-5.png)

### Principle of Separation: The Electro-Osmotic Flow

The defining mechanism of CE is the **electro-osmotic flow (EOF)**, which allows the simultaneous separation of cations, anions, and neutral molecules in a single run.

1. **Ionization of Capillary Wall:** The inner wall of the fused silica capillary is rich in silanol groups. As the pH of the eluting buffer increases, these silanol groups ionize and gain a net negative charge.
2. **Formation of Cationic Layers:** The negatively charged capillary wall attracts cations from the buffer, forming two layers: an _immobile_ cationic layer fixed tightly to the wall and an adjacent _diffuse_ (mobile) cationic layer.
3. **Fluid Migration:** When a high-voltage electric field is applied, the diffuse layer of cations migrates aggressively toward the negatively charged pole (cathode). Because these cations are highly solvated, they drag the entire bulk of the buffer solvent with them, creating a powerful "current" known as the electro-osmotic flow.

### Order of Migration

The EOF creates a bulk flow toward the cathode that is so strong it overpowers the innate electrophoretic mobility of negatively charged ions. As a result, _all_ analytes are swept toward the cathode, but they separate based on their individual charge-to-mass ratios:

1. **Cations (Positively charged):** Move _fastest_. They have the highest mobility because they are pulled toward the cathode by both their own electrical charge and the driving force of the EOF.
2. **Neutral Molecules:** Move at an _intermediate_ speed. They possess no innate electrical mobility and are simply carried along at the exact speed of the EOF.
3. **Anions (Negatively charged):** Move _slowest_. They are repelled by the cathode and try to migrate toward the anode. However, the sheer force of the EOF overpowers them, effectively dragging them backward toward the cathode.

> **Mnemonic for CE Migration Order:** **C**ats **N**ever **A**pologize **C**ations $\rightarrow$ **N**eutrals $\rightarrow$ **A**nions

### Specialized Modes of Capillary Electrophoresis
By altering the internal medium of the capillary, CE can be adapted for specific molecular targets.

|Mode|Mechanism of Action|Clinical Application|
|---|---|---|
|**Zone Electrophoresis**|Utilizes a single buffer. Separates purely based on charge-to-mass ratio.|Standard separation of small peptides and ions.|
|**Capillary Isoelectric Focusing**|Capillary contains ampholytes. Molecules migrate to the point where ambient pH equals their isoelectric point.|High-resolution separation of closely related proteins.|
|**Gel Capillary Electrophoresis**|Capillary is filled with a porous gel. Separates molecules based purely on size (molecular weight).|DNA fragment analysis and protein sizing.|
|**Micellar Electrokinetic Capillary Chromatography (MEKC)**|Employs a detergent (e.g., sodium dodecyl sulfate) to form micelles in the buffer. Neutral molecules partition into the hydrophobic core of the micelles.|Separation of uncharged, hydrophobic molecules (e.g., pesticides, neutral drugs).|

### Clinical and Diagnostic Applications
CE provides results in a matter of minutes with nanoliter sample volumes, making it highly valuable in modern diagnostics.

- **Genetic Testing and DNA Sequencing:** CE is heavily utilized in automated Sanger sequencing. Fluorescently labeled dideoxynucleotide (ddNTP) terminated DNA fragments are separated by size via capillary gel electrophoresis. A laser reads the fluorescent colors as the fragments pass the detector, generating a computerized DNA sequence chromatogram.
- **Toxicology and Pharmacologic Monitoring:** CE is utilized to detect and quantify drugs, small aromatic compounds, pesticide exposures, and DNA adducts. When coupled with laser-induced fluorescence, it achieves extreme sensitivity, capable of detecting toxins in the low parts-per-billion range.
- **Biochemical Profiling:** Readily separates amino acids, proteins, carbohydrates, vitamins, and nucleotides from tiny biological fluid samples. Microchip electrophoresis, a miniaturized derivative of CE, has advanced point-of-care testing by utilizing these exact same principles.

$$ \text{Migration Velocity} = \text{Electrophoretic Mobility} + \text{Electro-osmotic Flow} $$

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
