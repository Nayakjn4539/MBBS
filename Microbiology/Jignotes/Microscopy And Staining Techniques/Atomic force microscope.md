---
status: pending
tags: []
subject: Microbiology
topic: Microscopy And Staining Techniques
up: 12
---

# Atomic force microscope

### Atomic force microscope (AFM)

The atomic force microscope belongs to a relatively new class of instruments known as scanning probe microscopes. It is a powerful structural tool in microbiology and molecular biology used to visualize structures at the atomic and molecular level. 

> [!warning] Diagram Alert
> Diagram showing the basic components of an atomic force microscope, including the cantilever, laser, photodiode detector, and sample surface

### Mechanisms
*   The fundamental mechanism of the atomic force microscope involves measuring surface features by moving a very sharp probe over the surface of the object or specimen.
*   As the probe interacts with the surface, it maps the topography, allowing scientists to view individual atoms or molecules on the surface of the specimen.

### Uses
*   **High-Resolution Visualization**: Enables scientists to view individual atoms or molecules on the surface of a specimen.
*   **Protein Interactions**: Used to study the interactions between [[Protein|proteins]] of bacteria, such as those on the surface of [[Escherichia coli]].
*   **Nucleic Acid Imaging**: Used to visualize fragments of [[DNA]] and visually observe [[Enzyme|enzymes]] attached to the DNA strands.

*(Note: The following sections detailing the specific types, parts, advantages, and disadvantages of the atomic force microscope include information that is not from your sources. You may want to independently verify this information.)*

### Parts of the Atomic Force Microscope
*   **Cantilever**: A flexible microscopic beam that moves up and down in response to atomic forces between the tip and the sample.
*   **Probe/Tip**: A very sharp point attached to the free end of the cantilever that physically interacts with the specimen surface.
*   **Laser**: Shines a highly focused beam onto the back of the cantilever to track its deflection.
*   **Photodiode detector**: A sensor that detects the reflected laser beam to measure the exact microscopic movement of the cantilever.
*   **Piezoelectric scanner**: Moves the sample or the probe in three dimensions (x, y, and z axes) with sub-nanometer precision to create the image grid.

### Types of AFM Modes
| AFM Mode | Description | Best Used For |
| :--- | :--- | :--- |
| **Contact Mode** | The tip is dragged directly across the specimen surface. | Hard surfaces; can damage soft biological samples. |
| **Non-contact Mode** | The tip hovers very close to the surface without touching it, measuring attractive forces. | Soft biological samples, preventing degradation. |
| **Tapping Mode** | The cantilever oscillates, and the tip intermittently taps the surface. | High-resolution imaging of delicate biological samples (e.g., DNA, proteins). |

### Advantages
*   **Three-Dimensional Surface Profiling**: Provides true 3D topography of a specimen surface.
*   **No Vacuum Required**: Unlike the [[electron microscope]], it can operate in ambient air or even liquid environments.
*   **Living Cells**: Because it can operate in fluid, it allows the direct observation of living biological macromolecules and cells in real-time.
*   **No Special Coating**: Does not require chemical staining or heavy metal coating (unlike electron microscopy).

### Disadvantages
*   **Slow Scan Time**: Scanning an image takes significantly longer compared to a light microscope or electron microscope.
*   **Small Field of View**: The maximum imaging area is typically limited to a relatively small area (around 150x150 micrometers).
*   **Artifacts**: The resulting image can be distorted if the probe tip is not perfectly sharp or if it becomes contaminated during the scan.
*   **Vibration Sensitivity**: Highly sensitive to acoustic vibrations and thermal noise, requiring specialized vibration isolation tables.

### Mnemonic
To remember the functional parts of an atomic force microscope, remember **C-P-L-P-S** (**C**ats **P**lay **L**ike **P**anther **S**pies):
*   **C** = Cantilever
*   **P** = Probe
*   **L** = Laser
*   **P** = Photodiode detector
*   **S** = Scanner (Piezoelectric scanner)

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
