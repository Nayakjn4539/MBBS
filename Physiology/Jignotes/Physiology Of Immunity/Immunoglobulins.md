---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Immunity
up: 504
---

# Immunoglobulins

### Immunoglobulins (Antibodies)

Immunoglobulins (Igs), commonly known as [[antibodies]], are highly specialized gamma globulins produced by plasma cells (differentiated [[B lymphocytes]]). They serve as the primary effector molecules of [[humoral immunity]], playing a critical role in recognizing, neutralizing, and eliminating foreign antigens such as bacteria and viruses.

#### Structure of Immunoglobulins
The basic structural unit of most immunoglobulins is a symmetrical, Y-shaped glycoprotein composed of four polypeptide chains. 

> [!warning] Diagram Alert
> schematic structure of a typical immunoglobulin G molecule showing heavy chains, light chains, Fab and Fc portions, and disulfide bonds

*   **Polypeptide Chains:**
    *   **Heavy chains (H):** Two identical, longer inner chains. There are nine types of heavy chains in humans, which determine the antibody class.
    *   **Light chains (L):** Two identical, shorter outer chains. These can be either **kappa ($\kappa$)** or **lambda ($\lambda$)** types. 
*   **Linkages:** The chains are covalently held together by interchain disulfide bridges that permit flexibility. Intrachain disulfide bridges also stabilize the individual loops within the chains.
*   **Hinge Region:** A flexible central portion on the heavy chains that allows the two "arms" of the Y-shape to move and bind to repeating antigens.
*   **Functional Regions:**
    *   **Fab portion (Fragment, antigen-binding):** The variable (V) segments of both heavy and light chains form the tips of the Y-shape. This region determines the extreme specificity of the [[antibody]] to uniquely bind to an antigen.
    *   **Fc portion (Fragment, crystallizable):** The constant (C) segments of the heavy chains form the "stem" of the Y-shape. This is the effector portion of the molecule responsible for binding to [[macrophages]] (promoting [[Phagocytosis|phagocytosis]]), and activating the [[complement system]].

#### Process of Generation: Genetic Basis of Diversity
The immune system can produce an estimated $10^{15}$ different immunoglobulin molecules to match virtually any foreign antigen without prior exposure. This immense diversity is generated at the genetic level during [[B cell development]] through several key mechanisms:

1.  **V(D)J Recombination:** The genetic coding for the variable portion of the heavy chains is split into distinct segments: Variable (V), Diversity (D), and Joining (J).
    *   The gene family contains hundreds of V segments, ~20 D segments, and 4 J segments.
    *   During development, one V, one D, and one J segment are selected strictly at random and recombined to form the heavy chain variable region.
    *   Light chains undergo a similar process but lack the D segment (only V and J segments are recombined).
2.  **Junctional site diversity:** The segments join in an imprecise and variable manner, shifting the reading frame slightly and altering the amino acid sequence.
3.  **Junctional insertion diversity:** Extra, random nucleotides are sometimes added at the joining sites by enzymes during the recombination process.
4.  **Somatic mutation:** Following activation by an antigen, B cells undergo rapid point mutations in the variable genes, further refining and adding variability to the antigen-binding site.

#### Variations and Properties (Classes of Immunoglobulins)
There are five main classes (isotypes) of immunoglobulins determined by the structure of their heavy chains ($\gamma$, $\alpha$, $\mu$, $\delta$, $\varepsilon$). 

> **Mnemonic to remember Immunoglobulin Classes:**
> **GAMED** (**G**gG, **A**gA, **M**gM, **E**gE, **D**gD) - Ordered roughly by their prevalence and clinical familiarity.

| Characteristic | [[IgG]] | [[IgA]] | [[IgM]] | [[IgD]] | [[IgE]] |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Heavy Chain Type** | $\gamma$ ($\gamma$1-4) | $\alpha$ ($\alpha$1-2) | $\mu$ | $\delta$ | $\varepsilon$ |
| **Additional Chains** | None | J chain, Secretory Component (SC) | J chain | None | None |
| **Structural Form** | Monomer | Monomer; Dimer (with J/SC chain); Trimer (with J chain) | Pentamer (with J chain) | Monomer | Monomer |
| **Plasma Conc. (mg/dL)** | ~1000 | ~200 | ~120 | ~3 | ~0.05 |
| **Half-Life (days)** | 21 | 6 | 5 | 3 | 2 |
| **Complement Activation**| Yes | Yes | Yes (Strongest) | No | No |
| **Crosses Placenta** | Yes | No | No | No | No |
| **Primary Functions** | Main secondary response; systemic defense; crosses placenta for neonatal immunity. | Localized protection in external secretions (tears, breast milk, intestinal mucosa). | Primary immune response; powerful complement system activator. | Antigen recognition receptor on the surface of [[B cells]]. | Reagin activity; binds to mast cells and [[basophils]] triggering [[histamine]] release (allergies). |

*Note: Data derived from.*

#### Special Note on IgA and the Mucosal Immune System
*   **Secretion:** IgA is the predominant antibody defending mucosal surfaces (gastrointestinal, respiratory, genitourinary tracts). 
*   **Transport Mechanism:** After naive T cells are activated in Peyer's patches, they promote B cells to differentiate and infiltrate mucosal tissues. These plasma cells secrete dimeric IgA.
*   **Protection:** Local epithelial cells produce a polypeptide called the Secretory component (SC). SC acts as a receptor, binding to the IgA dimer, transporting it across the epithelium via exocytosis, and protecting it from enzymatic degradation in harsh external environments (like the gut). 
*   **Breast Milk:** Secretory IgA is highly concentrated in breast milk, providing vital passive immune protection to infants with immature immune systems.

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
