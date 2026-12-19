---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 352
---

# Quantitative assays

### Principles of Quantitative Assays

Quantitative assays are serological techniques used to determine the exact amount of an [[antigen]] or [[Antibody]] present in a clinical specimen. Unlike qualitative tests, which only indicate the presence or absence of a target, quantitative tests provide a measurable value.

*   **Mechanism:** The patient's serum undergoes a serial dilution. Each diluted sample is then mixed with a known, fixed quantity of antigen (or Antibody).
*   **Measurement:** The final measurement is expressed in terms of a titer. 
*   **Definition of Titer:** The antibody titer of a serum is defined as the highest dilution of the sample that still shows an observable reaction with the antigen. 

> [!warning] Diagram Alert
> flowchart representing the serial dilution of serum in test tubes to determine the highest dilution showing visible agglutination (antibody titer)

### Clinical Significance and Advantages

The primary advantage of quantitative assays over qualitative assays is the elimination of false-negative results caused by disproportionate concentrations of reagents. 

*   **[[Marrack's Lattice hypothesis]]:** Optimal antigen-antibody reaction and visible precipitation or agglutination only occur when antigen and Antibody molecules are present in proportionate equivalence. 
*   **Prozone phenomenon:** If either the Antibody or the antigen is present in massive excess, the cross-linking fails, and no visible reaction occurs (leading to a false negative). 
*   **Solution:** By performing serial dilutions of the serum, the technologist artificially reduces the concentration of the excess component until it reaches the zone of equivalence, thereby preventing the prozone phenomenon and distinguishing true negatives from false negatives.

### Common Types of Quantitative Assays

Various immunological techniques have been modified to yield quantitative results rather than simple positive/negative readouts.

#### 1. Radial Immunodiffusion
Also known as **single diffusion in two dimensions**.
*   **Procedure:** An agar gel is incorporated with a specific Antibody. Wells are cut into the gel, and drops of the target antigen are placed into the wells.
*   **Reaction:** The antigen diffuses radially in all directions to meet the Antibody, forming ring-shaped bands of precipitation (halos) around the well.
*   **Quantification:** The diameter of the precipitation ring is directly proportional to the concentration of the antigen in the well.

#### 2. Rocket Electrophoresis
Also known as **one-dimensional single electro-immunodiffusion**.
*   **Procedure:** It combines[[Biochemistry/Jignotes/Plasma Proteins/Electrophoresis]]] with immunodiffusion. Antiserum is mixed into agarose gel on a slide, wells are punched, and increasing concentrations of antigen are added. An electric current is then applied.
*   **Reaction & Quantification:** Precipitation forms in the shape of cone-like structures resembling rockets. The length of these "rockets" directly corresponds to the concentration of the antigen.

> [!warning] Diagram Alert
> rocket electrophoresis slide showing cone-like precipitation bands of varying heights corresponding to different antigen concentrations

#### 3. Radioimmunoassay (RIA)
*   **Function:** A highly sensitive and specific technique used for the quantitative detection of antigens such as [[Functional Organization Of The Human Body And Control Of Internal Environment\|hormones]], [[Protein|proteins]], drugs, and microbial antigens (e.g., [[Hepatitis B\|HBsAg]]).
*   **Sensitivity:** Can detect concentrations as minute as <0.01 µg/ml. 
*   *Note:* Due to the radiation hazards associated with the radioactive isotopes used for labeling, the use of [[Radioimmunoassay]] has significantly declined.

#### 4. ELISPOT Test
A quantitative modification of the [[Enzyme-linked immunosorbent assay]] (ELISA).
*   **Function:** Allows for the quantitative detection of specific cells, such as antibody-producing cells (plasma cells) or cytokine-producing cells (e.g., [[macrophages]]).
*   **Quantification:** The assay produces insoluble colored spots in the microtiter well. The number of colored spots directly corresponds to the number of cytokine-producing cells or antibody-producing cells present in the suspension.

#### 5. Quantitative VDRL Test
Used for monitoring the severity and treatment response in [[syphilis]].
*   **Procedure:** If a standard qualitative VDRL test is reactive, a quantitative test is performed.
*   **Quantification:** The serum undergoes serial dilutions (1:2, 1:4, 1:8, etc.) using 0.9% saline to determine the exact antibody titer.

### Summary of Quantitative Assays 

| Assay Type | Target Measured | Principle of Quantification |
| :--- | :--- | :--- |
| **Radial Immunodiffusion** | Antigen | Diameter of the precipitation ring |
| **Rocket Electrophoresis** | Antigen | Length of the cone-like precipitation band |
| **Radioimmunoassay** | Antigen | Amount of unbound radioactive isotope |
| **ELISPOT Test** | Plasma cells / Cytokine-producing cells | Number of colored spots formed in the well |
| **Quantitative VDRL** | Antibody titer | Highest serial dilution yielding visible clumps |

> **Mnemonic to Remember Quantitative Immunoassays:**
> **R**ockets **R**adiate **E**xact **Q**uantities!
> *   **R**ockets = **Rocket electrophoresis**
> *   **R**adiate = **Radial immunodiffusion** & **Radioimmunoassay** (RIA)
> *   **E**xact = **ELISPOT test**
> *   **Q**uantities = **Quantitative VDRL**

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
