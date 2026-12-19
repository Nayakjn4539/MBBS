---
status: pending
tags: []
subject: Microbiology
topic: Microscopy And Staining Techniques
up: 8
---
# Electron microscope

### **Types of Electron Microscopes**

The electron microscope (EM) utilizes accelerated electrons to illuminate and magnify specimens. Since the wavelength of electrons is up to 100,000 times shorter than that of visible light photons (approximately 0.005 nm), the EM provides vastly superior resolving power compared to light microscopes. There are two main types of electron microscopes:

1. **[[Transmission electron microscope]] (TEM):** The most common type. Electrons pass *through* an ultra-thin specimen. Denser regions of the specimen scatter more electrons and appear darker on the image, while electron-transparent regions appear brighter. It can resolve particles as close as 0.001 µm apart.
2. **[[Scanning electron microscope]] (SEM):** Produces a highly detailed, three-dimensional image by detecting electrons that are *emitted* from the surface of the object rather than transmitted through it. It provides a resolution of 7 nm or less.

---

### **Parts of the Electron Microscope**

*   **Electron gun:** Generates the high-speed electron beam.
*   **Vacuum chamber:** Provides a fully vacuumed pathway; electrons must travel in a vacuum because air molecules would deflect them through collisions.
*   **Electromagnetic lenses:** Replaces the glass lenses used in light microscopes. 
    *   *Magnetic condenser:* Focuses the electron beam onto the specimen.
    *   *Objective lens and Projector lenses:* Focus the scattered electrons to form an enlarged, visible image.
*   **Metal grid:** Acts as the specimen mount, usually made of copper.
*   **Fluorescent screen or Photographic film:** Captures the final magnified image.

> [!warning] Diagram Alert
> A schematic of a transmission electron microscope showing the electron gun, magnetic condenser, specimen on a copper grid, objective lens, projector lens, and the final fluorescent screen

---

### **Mechanisms and Specimen Preparation**

Because the specimen must withstand electron bombardment in a high vacuum, biological samples require meticulous preparation. Bacterial cells are too thick and must be processed into ultra-thin slices (20–100 nm) to allow electrons to pass through.

**Mnemonic for TEM Specimen Preparation:** **F**irst **D**o **E**xamine **S**lices 
*   **F**ixation: Cells are stabilized using chemical fixatives like glutaraldehyde or osmium tetroxide.
*   **D**ehydration: The specimen is dehydrated completely using organic solvents like acetone or ethanol.
*   **E**mbedding: The dehydrated specimen is embedded in a plastic polymer and hardened into a solid block.
*   **S**licing: The block is cut into ultra-thin slices using an ultramicrotome knife and mounted on a copper slide.

#### **Techniques to Increase Contrast:**
*   **Heavy Metal Staining:** Solutions of heavy metal salts, such as lead citrate and uranyl acetate, bind to cell structures to make them more electron-opaque.
*   **Negative Staining:** The background is rendered dark using a thin film of phosphotungstic acid or uranyl acetate, while the specimen appears bright. This is highly effective for studying virus morphology.
*   **Shadowing:** The specimen is coated with a thin film of platinum or other heavy metal from a 45° angle. The coated side scatters electrons (appearing light), while the uncoated shadow region appears dark, giving a 3D effect useful for visualizing bacterial flagella.
*   **Freeze-etching:** Cells are rapidly frozen in liquid nitrogen, placed in a vacuum, fractured with a pre-cooled knife to expose internal organelles, and subjected to sublimation. A platinum/carbon replica is made, reducing chemical artefacts.

---

### **Uses of the Electron Microscope**

*   **Virology:** Crucial for the rapid detection and morphological identification of non-cultivable viruses. For example, distinguishing the bullet shape of the [[Rabies virus]], the wheel shape of [[Acute Diarrhoeal Diseases|Rotavirus]], or the petal-shaped peplomers of Coronavirus.
*   **Ultrastructural Study:** Resolves fine, minute details of microorganisms, including internal cell organelles, fimbriae, and bacterial flagella.
*   **Immuno-electron microscopy:** Specific antiviral antibodies are mixed with the specimen to clump viral particles together, making them easier to centrifuge and visualize. Alternatively, antibodies are tagged with electron-dense molecules like [[Iron Storage|ferritin]] to pinpoint specific antigens as black dots.

---

### **Advantages and Disadvantages**

#### **Advantages:**
*   **Exceptional Resolving Power:** Capable of resolving structures as small as 0.5 nm (and sometimes 0.1 nm practically).
*   **Unmatched Magnification:** Can achieve practical magnifications exceeding 100,000x.

#### **Disadvantages:**
*   **Cannot View Living Organisms:** The required high-vacuum environment and complex preparation methods instantly kill biological specimens.
*   **High Cost & Complexity:** It is highly expensive, labor-intensive, and demands sophisticated technical expertise.
*   **Low Sensitivity & Specificity in Diagnostics:** Direct visualization has a high detection threshold, requiring a minimum of $10^7$ virions/mL to be effective.

---

### **Comparison: Light Microscope vs. Electron Microscope**

| Features | Light microscope | Electron microscope |
| :--- | :--- | :--- |
| **Highest practical magnification** | About 1,000 to 1,500x | Over 100,000x |
| **Best resolution** | 0.2 µm | 0.5 nm |
| **Radiation source** | Visible light | Electron beam |
| **Medium of travel** | Air | High vacuum |
| **Specimen mount** | Glass slide | Metal grid (usually copper) |
| **Type of lens** | Glass | Electromagnet |

*(Data derived from standard comparative features)*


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
