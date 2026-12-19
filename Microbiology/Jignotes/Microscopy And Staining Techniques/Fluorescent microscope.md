---
status: pending
tags: []
subject: Microbiology
topic: Microscopy And Staining Techniques
up: 10
---

### Fluorescent Microscope

**Mechanism and Principle**
The fluorescence microscope operates on the principle of **fluorescence**, which is the ability of certain compounds to absorb short-wavelength light and emit it at a longer wavelength. 
*   **Excitation:** The specimen is exposed to high-energy, short-wavelength [[Radiation Carcinogenesis|ultraviolet light]] (UV rays).
*   **Emission:** The excited fluorochromes (fluorescent dyes) in the specimen absorb this invisible UV light and emit lower-energy, longer-wavelength visible light.
*   The result is a brightly glowing object against a dark background, which dramatically increases the contrast and extends the resolving power.

> [!warning] Diagram Alert
> Ray diagram of a fluorescent microscope showing the light path from the mercury lamp, through the excitation filter, reflecting off the dichromatic mirror onto the specimen, and emitting visible light through the barrier filter to the eyepiece

**Major Parts of a Fluorescent Microscope**
*   **Light source:** Typically a mercury lamp or a laser beam that emits UV rays.
*   **Excitation filter:** Designed to selectively allow only short-wavelength ultraviolet light (around 400 nm, known as the exciting wavelength) to pass through while blocking other long-wavelength rays.
*   **Dichromatic mirror (Dichroic mirror):** Reflects the short-wavelength exciting rays down onto the specimen. When the specimen emits fluorescent light (higher wavelength), the mirror allows these longer wavelengths to pass upwards to the eyepiece.
*   **Barrier filter:** Positioned after the objective lenses, this filter removes any remaining dangerous ultraviolet light to protect the viewer's eyes and filters out blue/violet light to maximize the image's contrast.

**Types of Fluorescent Microscopes**
1.  **Epifluorescence microscope:** The simplest and most common format of the fluorescence microscope where illumination and detection occur from the same side of the specimen.
2.  **Confocal scanning laser microscope (CSLM):** An advanced design that couples a laser light source to the microscope. It uses optical sectioning and a pinhole to eliminate stray light from out-of-focus planes. Digital images from different vertical layers are overlaid to construct a high-resolution, three-dimensional image.
3.  **LED fluorescence microscope:** Uses Light Emitting Diodes (LED) rather than traditional mercury vapor lamps. Recommended by the WHO for diagnosing [[tuberculosis]], as they are less expensive, battery-operated, and do not require a dark room.

**Uses and Common Fluorochromes**
Fluorescence microscopy is extensively used in clinical diagnostic microbiology. 

| Application | Fluorochrome / Dye | Target / Organism |
| :--- | :--- | :--- |
| **Auto-fluorescence** | None (Naturally fluoresces) | [[Cyclospora]] (a protozoan parasite). |
| **Bacterial Cell Wall** | Auramine O / Auramine phenol / Rhodamine | Binds to mycolic acid to detect [[Mycobacterium tuberculosis]]. Appears as brilliant green/yellow dots against a dark background. |
| **Parasite Detection** | Acridine orange | Binds to [[DNA]] to detect malaria parasites in Quantitative buffy coat (QBC) examinations. |
| **Fungal Elements** | Calcofluor white | Binds to chitin to identify the fungal cell wall in clinical specimens. |
| **[[Immunofluorescence]]** | Fluorescein isothiocyanate (FITC) / Lissamine rhodamine | Tags specific antibodies to detect antigens (e.g., [[Gram Negative Bacilli infections#Legionella pneumophila\|Legionella pneumophila]], [[rabies virus]] in brain smears). |

*Note: Immunofluorescence can be further classified into Direct (staining the antigen directly) and Indirect (detecting patient antibodies using a secondary fluorescent anti-human antibody) methods.*

**Advantages**
*   **High Contrast & Visibility:** Provides excellent contrast by rendering targeted structures as brightly glowing objects against a pitch-black background.
*   **Enhanced Sensitivity & Specificity:** When coupled with immunofluorescence, it allows for the precise and rapid identification of specific pathogens, even those that are difficult to culture or stain with ordinary dyes (e.g., [[Treponema pallidum]]).
*   **3D Imaging:** Confocal microscopy allows for precise 3D rendering of thick specimens.
*   **Accessibility:** Modern LED fluorescence microscopy removes the need for expensive mercury bulbs and dark rooms, making it highly suitable for field studies and resource-limited settings.

**Disadvantages**
*   **High Cost:** Traditional fluorescent microscopes and confocal models are highly expensive compared to bright-field microscopes.
*   **Photobleaching:** Prolonged exposure to the exciting light causes the fluorochromes to lose their ability to fluoresce over time.
*   **Complexity:** Requires specific fluorescent dyes and carefully conjugated antibodies to visualize pathogens.
*   **Safety Hazards:** Standard mercury-vapor lamps emit harmful ultraviolet light that can damage the viewer's eyes if the barrier filter is inadequate or removed.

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
