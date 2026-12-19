---
status: pending
tags: []
subject: Microbiology
topic: Hospital Infection Control
up: 437
---

# Filtration of Liquid

### Principles of Liquid Filtration
Filtration is an excellent physical method for removing microbial populations from liquids. It is exclusively utilized for the sterilization of heat-labile materials that would otherwise be destroyed by conventional heat-based sterilization methods. 

**Major Indications for Liquid Filtration:**
*   Vaccines
*   Antibiotics
*   [[Streptococcus pyogenes#Toxins|Toxins]]
*   Serum and body fluids
*   Sugar solutions and urea solutions

> [!warning] Diagram Alert
> Flowchart comparing the particle retention mechanisms of Depth Filters versus Membrane Filters

### Types of Filters
There are two primary categories of filters used in a microbiology laboratory setting: depth filters and membrane filters. 

#### 1. Depth Filters
*   **Mechanism**: These are porous filters that retain particles throughout the entire depth of the filter matrix, rather than just on the surface.
*   **Composition**: Made of random mats of metallic, polymeric, or inorganic materials.
*   **Classical Examples**:
    *   **Berkefeld filters**: Candle filters made of diatomaceous earth.
    *   **Chamberland filters**: Made of unglazed porcelain.
    *   **Seitz filters** and **Sterimat filters**: Asbestos-based filters.
    *   **Sintered glass filters**.

*Mnemonic for Depth Filters*: **B**ig **C**hemists **S**tudy **S**olutions (**B**erkefeld, **C**hamberland, **S**eitz, **S**intered glass).

#### 2. Membrane Filters
*   **Mechanism**: These are the most widely used filters for bacterial filtration today. They are highly porous and act like a sieve, retaining all particles on their surface that are larger than their specific pore size.
*   **Composition**: Typically manufactured from cellulose acetate, cellulose nitrate, polycarbonate, polyvinylidene fluoride, or other synthetic polymers.
*   **Pore Sizes & Applications**:
    *   **0.22 µm pore diameter**: The most commonly used size; it successfully removes most bacteria from the liquid, though it allows viruses to pass through.
    *   **0.45 µm pore diameter**: Specifically used in water microbiology to retain coliform bacteria.
*   **Syringe filters**: A practical adaptation where syringes are fitted with membrane discs of different diameters; the fluid is forced through the membrane by pressing the piston.

### Comparison of Filter Types

| Feature | Depth Filters | Membrane Filters |
| :--- | :--- | :--- |
| **Retention Mechanism** | Traps particles throughout the depth of the filter matrix | Retains particles purely on the surface |
| **Composition** | Random mats of inorganic/polymeric materials | Synthetic materials like cellulose acetate and polycarbonate |
| **Examples** | Berkefeld filters, Chamberland filters, Seitz filters | Syringe filters |
| **Usage in Labs** | Largely historical or for pre-filtration of highly viscous liquids | Most widely used for modern bacterial filtration |

### Efficacy Testing (Biological Indicators)
To ensure that the filtration process successfully achieved sterilization, specific biological indicators are used to test filter efficacy. The standard test organisms for bacterial filters include:
*   ***Brevundimonas diminuta***
*   ***Serratia marcescens***

### Limitations of Filtration
While highly effective for large pathogens, filtration has strict limitations regarding smaller infectious agents. 
*   Because typical filter pore sizes range from 0.22 µm to 0.75 µm, they retain standard bacteria but allow viruses and cell-wall-deficient bacteria like **mycoplasma** to pass through. 
*   Therefore, preparations processed exclusively via bacterial filters may not be completely safe for clinical use if viral or mycoplasma contamination is suspected.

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
