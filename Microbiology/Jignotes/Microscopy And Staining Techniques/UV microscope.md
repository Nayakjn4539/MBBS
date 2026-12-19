---
status: pending
tags: []
subject: Microbiology
topic: Microscopy And Staining Techniques
up: 17
---

# UV microscope

### Mechanisms and Principles of UV/Fluorescence Microscopy

The ultraviolet microscope (most commonly utilized in the form of a fluorescence microscope) relies on the phenomenon of fluorescence. It utilizes short-wavelength, invisible ultraviolet rays to illuminate a specimen, which then emits visible light of a longer wavelength. 

1. **Excitation:** Specimens are either naturally fluorescent or stained with fluorescent dyes (also known as fluorochromes or fluorophores).
2. **Illumination:** When these dyes are exposed to [[Radiation Carcinogenesis|ultraviolet light]] (around 400 nm), they absorb the high-energy, short-wavelength rays.
3. **Emission:** The absorbed energy excites the dye, causing it to emit lower-energy, longer-wavelength rays, which fall into the visible light spectrum.
4. **Resolution:** Because the wavelength of ultraviolet light is shorter than that of visible light, the resolving power is proportionately extended, allowing for high-detail visualization.

> [!warning] Diagram Alert
> light pathway of a fluorescence microscope showing the UV light source, excitation filter, dichromatic mirror, specimen, and barrier filter

### Parts of the Fluorescence Microscope

*   **Light source:** Typically a mercury lamp or laser that emits high-intensity ultraviolet rays.
*   **Excitation filter:** Designed to selectively allow only short-wavelength ultraviolet light (the exciting wavelength) to pass through while blocking all other long-wavelength rays.
*   **Dichromatic mirror (Dichroic mirror):** Reflects the exciting UV rays downward so that they fall directly onto the treated specimen. 
*   **Objective lens:** Gathers the emitted fluorescent light from the excited specimen.
*   **Barrier filter:** Positioned after the objective lenses. It removes any remaining ultraviolet light (which could damage the viewer's eyes) and filters out residual blue/violet light to maximize the contrast of the final image.

### Types of UV/Fluorescence Microscopes

| Type of Microscope | Characteristics and Mechanisms |
| :--- | :--- |
| **Epifluorescence microscope** | The simplest and most routine format. UV light is directed onto the specimen from above (epi-illumination) rather than passing through it. Emitted light is captured back through the same objective. |
| **Confocal scanning laser microscope (CSLM)** | An advanced design that couples a laser light source with a scanning device. It directs the laser beam through a pinhole to precisely adjust the plane of focus to a specific vertical layer within the specimen (optical sectioning). It rejects stray, out-of-focus light to generate highly clear, three-dimensional image reconstructions. |

### Uses and Applications in Medical Microbiology

The primary application of UV microscopy in diagnostic microbiology is the detection of specific pathogens utilizing specific fluorochromes.

**1. Auto-fluorescence**
Certain microbes possess naturally fluorescent structures (like chlorophyll) and will directly fluoresce under a UV lamp without staining. 
*   *Example:* [[Cyclospora]] (a protozoan parasite).

**2. Microbes Coated with Fluorescent Dyes**
Specific dyes have affinities for distinct cellular structures:
*   **Auramine O / Auramine phenol / Rhodamine:** Strongly absorbed by mycolic acid in the cell wall of [[Mycobacterium tuberculosis]]. Under UV light, the tubercle bacilli appear as bright, glowing yellow/luminous objects against a dark background.
*   **Acridine orange:** Binds to DNA/RNA. Widely used for the detection of malaria parasites in the quantitative buffy coat (QBC) examination.
*   **Calcofluor white:** Specifically binds to chitin in the fungal cell wall.

*Mnemonic for commonly used Fluorescent Dyes:* 
**MACA** 
**M**ycolic acid stains with **A**uramine O.
**C**hitin stains with **C**alcofluor white.
**A**cridine Orange stains **A**cids (Nucleic acids/DNA).

**3. [[Immunofluorescence]] (Fluorescent-Antibody Technique)**
This technique uses specific [[immunoglobulins]] labeled with a fluorochrome, such as fluorescein isothiocyanate (FITC).
*   **Direct Immunofluorescence:** The fluorochrome-labeled antibody binds directly to cell surface antigens on the pathogen (e.g., detecting [[Gram Negative Bacilli infections#Legionella pneumophila|Legionella pneumophila]] in sputum, or [[rabies virus]] antigens in corneal smears and brain biopsies).
*   **Indirect Immunofluorescence:** An unlabeled primary antibody binds the target antigen, and a secondary fluorochrome-labeled antibody targets the primary antibody. This intensifies fluorescence and is highly sensitive for detecting serum antibodies (e.g., in [[syphilis]] diagnostics).

### Advantages

*   **Enhanced Resolution:** Use of shorter wavelength UV light slightly extends the maximum resolving power compared to standard bright-field microscopy.
*   **High Sensitivity and Specificity:** When combined with immunofluorescence, specific pathogens can be identified rapidly and accurately, even in mixed samples.
*   **High Contrast:** Brightly glowing organisms stand out vividly against a pitch-black background, reducing the time needed to screen clinical slides (e.g., scanning for acid-fast bacilli).
*   **3D Reconstruction:** Confocal UV variants allow for highly detailed three-dimensional rendering of thick specimens.

### Disadvantages

*   **Safety Hazards:** Ultraviolet rays can cause severe retinal damage if the barrier filter fails or is bypassed.
*   **Cost and Maintenance:** The equipment, including mercury lamps, lasers, and high-quality optical filters, is expensive and requires regular maintenance.
*   **Fading (Photobleaching):** Fluorescent dyes lose their ability to fluoresce upon prolonged exposure to the exciting UV light, meaning slides cannot be permanently stored or viewed indefinitely.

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
