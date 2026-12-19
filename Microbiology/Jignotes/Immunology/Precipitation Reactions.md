---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 354
---

# Precipitation Reactions

#### Definition and Principle
When a soluble [[antigen]] reacts with its specific [[Antibody]] in the presence of optimal temperature, pH, and electrolytes (such as NaCl), it leads to the formation of an insoluble antigen-antibody complex known as a precipitate. If this reaction occurs in a gel medium, the antigen-antibody complex manifests as an insoluble precipitate band. The visibility of this reaction depends heavily on the ratio of the interacting components; an excess of antibody in the patient's serum can lead to the prozone phenomenon, resulting in false-negative reactions. To overcome the prozone phenomenon, the test must be performed using serial dilutions of the serum. 

#### Types of Precipitation Reactions

##### 1. Precipitation in Liquid
*   **Ring Test:** This involves layering an antigenic extract over an antiserum in a narrow capillary tube. A visible ring of precipitate appears at the junction of the two liquids within minutes. 
    *   *Example:* Ascoli's thermoprecipitin test is used for the rapid diagnosis of [[Bacillus anthracis]] when the tissue sample is putrid and viable bacilli are unlikely to be found.
*   **Flocculation:** A modified precipitation reaction where the antigen-antibody complex remains suspended as visible clumps or floccules.
    *   *Example:* The [[Syphilis|VDRL test]] and RPR test act as non-treponemal screening tests for the diagnosis of syphilis.

##### 2. Immunodiffusion in Gel
These tests are performed on a solid support (like agar or agarose gel) which stabilizes the precipitate and allows diffusion of reactants.
*   **Single Diffusion in Two Dimensions (Radial Immunodiffusion):** The antiserum is incorporated directly into the agar gel poured on a slide or petri dish. The antigen is added to wells cut into the surface of the gel. As the antigen diffuses radially, ring-shaped bands of precipitation (halos) form around the well. The diameter of the ring is directly proportional to the concentration of the antigen.
    *   *Application:* It has been widely employed for the estimation of immunoglobulin classes (e.g., IgG, IgM, IgA) in sera.

##### 3. Electro-immunodiffusion
These methods combine the principles of diffusion with the speed and resolution of an electric current.
*   **Immunoelectrophoresis:** This technique combines electrophoresis and immunodiffusion on a glass slide layered with semisolid agar. The antigen undergoes electrophoresis first; then a rectangular trough is cut parallel to the migration path and filled with antiserum. Diffusion proceeds for 18-24 hours, and precipitation lines develop with each separated component.
    *   *Application:* Useful for identifying a number of antigens in human serum and detecting abnormal serum proteins, such as myeloma proteins.
*   **Counterimmunoelectrophoresis (CIEP):** The antigen and Antibody are placed in separate wells and driven towards each other under an electric current, leading to rapid precipitation.
    *   *Application:* Used for the rapid detection of microbial antigens in bodily fluids, such as pneumococcal capsular antigens in [[cerebrospinal fluid]] for diagnosing pyogenic meningitis.
*   **Rocket Electrophoresis:** This is a one-dimensional single electro-immunodiffusion technique mainly applied for the quantitation of antigens. The antiserum is mixed into the agarose and gelled. Wells are filled with increasing concentrations of the antigen and electrophoresed. Precipitation forms cone-like structures resembling a rocket, where the length of the rocket corresponds to the concentration of the antigen.

> [!warning] Diagram Alert
> Flowchart illustrating the classification of precipitation reactions into liquid-based (ring test, flocculation) and gel-based (immunodiffusion, electro-immunodiffusion), showing sub-types and clinical examples for each category

#### Key Clinical Applications of Precipitation Tests

| Test Name | Type of Reaction | Clinical Application / Disease |
| :--- | :--- | :--- |
| **Ascoli's thermoprecipitin test** | Ring Precipitation | Diagnosis of anthrax (Bacillus anthracis) from putrid animal tissues. |
| **VDRL test / RPR test** | Flocculation | Screening test for syphilis. |
| **Elek's gel precipitation test** | Immunodiffusion | *In vitro* toxigenicity testing for [[Corynebacterium diphtheriae]]. |
| **Radial immunodiffusion** | Single Diffusion in Two Dimensions | Quantitation of serum immunoglobulin classes. |
| **Immunoelectrophoresis** | Electro-immunodiffusion | Identification of normal and abnormal serum proteins like myeloma proteins. |

*Mnemonic for remembering common Precipitation Reactions:* 
**CRAVE** Precipitation
*   **C** = **C**ounterimmunoelectrophoresis (CIEP)
*   **R** = **R**adial immunodiffusion / **R**ocket electrophoresis / **R**PR
*   **A** = **A**scoli's thermoprecipitin test
*   **V** = **V**DRL test
*   **E** = **E**lek's gel precipitation test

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
