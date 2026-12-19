---
status: pending
tags: []
subject: Microbiology
topic: Microscopy And Staining Techniques
up: 15
---

# Scanning electron microscope

### **Scanning Electron Microscope (SEM)**

There are two main types of [[electron microscope]] utilized in medical microbiology: the [[Transmission electron microscope]] (TEM) and the Scanning electron microscope (SEM). The Scanning electron microscope uses an accelerated electron beam as a source of illumination, taking advantage of electron wavelengths that are up to 100,000 times shorter than visible light photons (approximately 0.005 nm). 

> [!warning] Diagram Alert
> Schematic representation of a Scanning Electron Microscope showing the electron gun, electromagnetic condenser and objective lenses, and secondary electron emission from the metal-coated specimen surface

#### **Parts of the Scanning Electron Microscope**
The components of an electron microscope differ fundamentally from a light microscope by using magnetic fields instead of glass:
*   **Electron gun**: Generates the accelerated electron beam.
*   **Electromagnetic lenses**: Used to focus the beam, including the condenser lens, objective lens, and projector lens.
*   **Specimen mount**: Usually a metal grid (e.g., copper) where the treated specimen is placed.
*   **Fluorescent viewing screen**: Captures the electrons to display the final image.

#### **Mechanism of Action**
*   **Surface Emission**: The SEM differs from the Transmission electron microscope (TEM) because it produces an image from electrons emitted by the object's surface rather than from electrons transmitted directly through it. 
*   **Metal Coating**: The specimen is first coated with a thin layer of heavy metals, typically vapourised gold or palladium.
*   **Image Formation**: When the primary electron beam bombards the metal-coated specimen, it causes the release of secondary electrons from the surface. These secondary electrons are collected and used to create a detailed representation of the specimen's exterior.

#### **Uses and Applications**
*   **Surface topography**: Used to examine the external surfaces and intricate topography of microorganisms in great detail.
*   **Morphological Studies**: Excellent for studying the 3D structure of bacterial cells, viral particles, and cellular appendages.

#### **Advantages**
*   **High Resolution**: Offers an exceptional resolving power with a resolution of 7 nm or less.
*   **Three-Dimensional Imaging**: Provides a highly detailed, 3D image of the external structure of the specimen.
*   **Depth of Field**: Produces sharp images with a dramatic depth of field compared to light microscopes.

#### **Disadvantages**
*   **Lack of Viability**: Can only be used to visualize dead organisms, as the preparation process and environment are lethal to living cells.
*   **Harsh Environment**: Requires a high vacuum environment for the electron beam to travel without colliding with air molecules.
*   **Complex Preparation**: Requires extensive and complex specimen preparation, including dehydration and metal coating.

---
**Mnemonic for SEM Characteristics:**
**S.E.M.**
**S** - **S**urface and **S**econdary electrons (looks at the topography, not inside).
**E** - **E**xtreme resolution (7 nm or less) and requires an **E**mpty vacuum.
**M** - **M**etal coating required (gold/palladium) and **M**icrobes must be dead.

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
