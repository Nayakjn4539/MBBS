---
status: pending
tags: []
subject: Physiology
topic: Blood And Plasma Proteins
up: 406
---

# Plasma

### Blood Plasma

Plasma is the fluid component of [[blood]], constituting approximately 55% of the total [[Blood Volume Measurement|blood volume]]. It is composed primarily of water and solid particles.

#### Composition of Plasma

Plasma is composed of 92% water and 8% solids (solutes). [[Plasma proteins]] make up 90% of these solid components.

| Component | Sub-category | Examples / Details |
| :--- | :--- | :--- |
| **Water** | - | 92% of plasma |
| **Solids (Solutes)** | **Organic** | 8% of plasma |
| | *Colloids* | Plasma proteins |
| | *Crystalloids* | [[Glucose]], [[Lipids\|lipid]], urea, [[Uric Acid Synthesis Inhibitors\|uric acid]], etc. |
| | **Inorganic** | - |
| | *Cations* | Naâº, Kâº, CaÂ²âº, MgÂ²âº, etc. |
| | *Anions* | Chloride, bicarbonate, phosphates, sulphates, etc. |

> [!warning] Diagram Alert
> Pie chart or flow chart showing the composition of plasma (Water vs Solids, and breakdown of organic and inorganic solids)

#### Difference Between Plasma and Serum

*   **Serum**: During blood coagulation, a soluble plasma protein called [[fibrinogen]] is removed from the plasma as it is utilized in the formation of [[Coagulation Cascade)|fibrin]] (the blood clot). Plasma without [[clotting factors]] is called serum.
*   *Mnemonic*: **S**erum = **P**lasma - **C**lotting Factors.

#### Major Plasma Proteins

There are three major plasma proteins: [[albumin]], globulin, and fibrinogen. 

#### Functions of Plasma (Mediated Primarily by Plasma Proteins)

*   **Maintenance of Oncotic Pressure**: Albumin is the main plasma protein responsible for maintaining oncotic pressure.
*   **Contribution to Blood Viscosity**: Plasma proteins contribute to about 50% of the viscosity of blood. This viscosity depends on the molecular shape of the plasma protein. For example, fibrinogen molecules, which are elongated and fibrillar in shape, contribute more to blood viscosity than ellipsoid albumin molecules.
*   **Immunity and Defense**: [[Antibodies]] are plasma proteins, specifically gamma globulins. These antibodies mediate [[humoral immunity]] that protects the body from infections, especially extracellular pathogens, and from the effects of toxic substances.
*   **Blood Coagulation**: Blood clotting depends on the concentration of fibrinogen, which forms the fibrin thread in the final step of blood coagulation. Additionally, other clotting factors like prothrombin are also plasma proteins.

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
