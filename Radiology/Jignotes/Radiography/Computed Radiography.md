---
status: pending
tags: []
subject: Radiology
topic: Radiography
up: 34
---

# Computed Radiography

# Computed Radiography (CR): The Basics

Computed radiography (CR) is a highly efficient imaging modality that bridges the gap between conventional film radiography and fully digital systems by digitizing the image capture process. Instead of relying on traditional photographic film, CR employs a reusable phosphor plate that operates on the fundamental principle of photostimulable luminescence (PSL). When this specialized phosphor is exposed to radiation, it absorbs and stores the radiation energy, which can later be stimulated by a laser light source to release luminescence proportional to the initial X-ray exposure. 

# The Anatomy of an Imaging Plate (IP)

The core component of the CR system is the Imaging Plate (IP), which sits inside a protective cassette and replaces the traditional screen-film setup. 

*   **Chemical Composition:** The imaging plate is primarily composed of barium fluorohalide phosphors, specifically Barium Fluorobromide (BaFBr) making up 85%, and Barium Fluoroiodide (BaFI) making up 15%.
*   **The Activator:** These phosphors are doped with trace amounts of Europium (Eu), which acts as a crucial activator. 
*   **Mechanism of Action:** Europium creates strategic structural defects in the crystal lattice, which permits the trapping of electrons in specialized regions known as *F centers*. When X-ray photons interact with the phosphor, the divalent Europium (Eu+2) atoms are oxidized into a trivalent state (Eu+3). The excited electrons are then trapped in these F centers, effectively storing the absorbed radiation energy.

# Step-by-Step Workflow of Computed Radiography

**Mnemonic to remember the CR workflow: P L A S T I C S**
*   **P** - **P**hosphor plate is exposed to X-rays.
*   **L** - **L**atent image is formed in the crystal lattice.
*   **A** - **A**ctivated by a red laser in the reader.
*   **S** - **S**ignal collection (blue-green light is emitted).
*   **T** - **T**ransformed into an analog electrical signal by a PMT.
*   **I** - **I**nformation is digitized by an ADC.
*   **C** - **C**omputer display and processing.
*   **S** - **S**crubbed (erased) clean by bright white light.

### Detailed Process
1.  **Exposure:** The patient is positioned, and the IP is exposed to the X-ray beam using conventional radiographic equipment.
2.  **Latent Image Formation:** Millions of electrons are trapped in the F centers upon exposure, creating an invisible, latent image that represents the intensity of the X-ray beam at each spatial location.
3.  **Laser Scanning:** The cassette is transported and inserted into a dedicated CR reader. The plate is extracted and scanned back and forth by a Helium-Neon (He-Ne) laser beam with a wavelength of 633 nm. 
4.  **Light Emission:** The red laser energy stimulates the trapped electrons, providing them with enough energy to escape the conduction band and return to the valence band. As they return to their ground state, they release their excess stored energy as visible blue-green or ultraviolet light at a wavelength of 390 nm.
5.  **Signal Collection & Amplification:** This emitted blue-green light is guided via fiberoptic light guides to an ultra-sensitive Photomultiplier Tube (PMT) or a Charge-Coupled Device (CCD). To ensure accuracy, an optical filter is placed in front of the PMT to block any scattered red laser light, allowing only the blue-green emission to pass through. The PMT collects these light photons and converts them into an amplified analog electronic signal.
6.  **Digitization:** The analog electrical signal is routed to an Analog-to-Digital Converter (ADC), where the signal is sampled, quantified, and transformed into a digital format.
7.  **Image Display:** The digital data undergoes image processing (like smoothing and edge enhancement) and is displayed on a monitor or printed as a hard copy.
8.  **Erasure:** The laser scan does not release all of the trapped electrons, meaning a residual image remains. To prepare the IP for its next use, it is flooded with an intensely bright white light, which flushes all remaining metastable electrons back to the valence band, completely erasing the plate.

# Advantages and Disadvantages

### Advantages
*   **Wide Dynamic Range:** CR imaging plates possess a vastly wider dynamic range and exposure latitude compared to conventional screen-film systems. This flexibility drastically reduces the need for repeat exposures due to over- or under-exposure.
*   **Dose Reduction:** Because CR systems are inherently faster than traditional 400-speed screen-film systems, diagnostically acceptable images can be obtained using a lower radiation dose. Technologists can utilize higher kVp and lower mAs techniques because image contrast can be digitally adjusted post-exposure.
*   **Digital Capabilities:** The digitized nature of the image allows for advanced post-processing manipulation and seamless integration with Picture Archiving and Communication Systems (PACS) for storage and teleradiology.
*   **Trauma Utility:** The flexible cassette system allows for easy manipulation and positioning for cross-table projections, making it highly useful in trauma settings.

### Disadvantages
*   **Spatial Resolution Limits:** The spatial resolution of CR (approximately 2.5 to 5.5 line pairs/mm) is generally inferior to that of high-detail conventional screen-film systems (which can achieve 8 to 12 lp/mm).
*   **Slower Workflow:** CR involves physical cassette handling, transportation, and processing time, making the workflow slower and more complex compared to Direct Radiography (DR). 
*   **Occupational Hazards:** Long-term handling and physical transport of heavy CR cassettes can lead to repetitive motion injuries for radiology personnel.

# Computed Radiography (CR) vs. Direct Radiography (DR)

| Feature | Computed Radiography (CR) | Direct Radiography (DR) |
| :--- | :--- | :--- |
| **Detector Technology** | Uses a Phosphor Plate (PSP) housed inside a removable cassette. | Uses a Flat Panel Detector that directly captures the image without a cassette. |
| **Image Capture Mechanism** | X-rays create a latent image on the plate, which is later stimulated by a laser beam to emit light. | X-rays are converted directly into electrical energy via the detector panel. |
| **Workflow Steps** | <ul><li>Load cassette</li><li>Position patient and tube</li><li>Perform exposure</li><li>Transport cassette to reader</li><li>Process cassette</li><li>Assess image quality</li></ul> <br> *Slower, more complex workflow.* | <ul><li>Position patient and tube</li><li>Perform exposure</li><li>Image is instantly sent to viewing station</li><li>Assess image quality</li></ul> <br> *Relatively faster workflow due to the elimination of cassettes.* |
| **Ergonomics & Cost** | Lower initial implementation cost but higher risk of repetitive motion injuries from cassette handling. | Higher initial setup costs but better ergonomic workflow and immediate turnaround time. |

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
