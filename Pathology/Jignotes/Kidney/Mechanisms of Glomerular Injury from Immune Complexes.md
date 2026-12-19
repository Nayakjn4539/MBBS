---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 676
---

# Mechanisms of Glomerular Injury from Immune Complexes

Glomerular injury is frequently mediated by immunologic mechanisms, with immune complex deposition being a primary driver of renal pathology. The kidneys are uniquely vulnerable to immune complex disease because blood is filtered at high pressure to form urine, creating an environment where circulating immune complexes readily concentrate and deposit within the glomerulus. 

#### 1. Modes of Immune Complex Deposition
The pathogenesis of immune complex-mediated glomerulonephritis involves two primary mechanisms of deposition:

*   **Circulating Immune Complex Deposition:** 
    *   Antigen-antibody complexes are formed systematically in the circulation and are subsequently trapped in the glomerulus.
    *   The antigens involved can be endogenous (e.g., [[DNA]] in [[systemic lupus erythematosus]]) or exogenous (e.g., microbial products like hepatitis B virus or [[tumour antigens]]).
    *   **Pathogenic Size:** Immune complexes that are of medium size and formed under conditions of slight antigen excess are the most highly pathogenic.
*   **In Situ Immune Complex Deposition:**
    *   *Fixed Intrinsic Tissue Antigens:* [[Antibodies]] bind directly to normal, fixed components of the glomerular basement membrane (GBM). A classic example is [[antibody]] directed against the noncollagenous domain of the alpha-3 chain of collagen type IV (the Goodpasture antigen), which yields a linear deposition pattern.
    *   *Planted Antigens:* Exogenous or endogenous antigens first localize (implant) within the glomerulus, and circulating antibodies subsequently bind to them locally to form an immune complex *in situ*.

#### 2. Mechanisms of Tissue Damage
Once immune complexes accumulate in the glomerulus, they trigger a cascade of inflammatory events that compromise the [[Role of capillary endothelium, basement membrane, and podocytes#Glomerular Filtration Barrier|glomerular filtration barrier]].

> [!warning] Diagram Alert
> Flowchart illustrating the sequence of events from immune complex deposition to complement activation, neutrophil chemotaxis, and ultimate glomerular tissue destruction

*   **Complement Activation:** The Fc component of the deposited [[Immunoglobulins|immunoglobulin]] (typically IgG or IgM) links with complement proteins, activating the classical complement pathway.
*   **Chemotaxis and Cellular Infiltration:** The activation of complement generates C5a, a potent chemoattractant that draws [[Leukocyte Classification#Neutrophils|neutrophils]] and [[macrophages]] into the glomerulus. 
*   **Enzymatic and Oxidative Injury:** The recruited neutrophils and macrophages release destructive [[Cytokines|cytokines]], proteolytic enzymes, and [[reactive oxygen species]] (ROS), which directly injure the [[Mechanisms maintining Fluidity of Blood\|endothelial cells]], mesangial cells, and the glomerular basement membrane.
*   **Direct Podocyte Damage (MAC-mediated):** In certain diseases like idiopathic membranous glomerulonephritis, leukocytic infiltration is notably absent. Instead, damage to the podocytes is mediated directly by the complement system via the membrane attack complex (MAC, C5b-C9).

#### 3. Patterns of Immune Complex Deposition
The exact location where immune complexes deposit dictates the morphologic pattern of injury and the resulting clinical syndrome. 

*Mnemonic for localizing immune complexes in the glomerulus:* 
**S**mart **M**edical **S**tudents **I**nvestigate!
*   **S**ubepithelial
*   **M**esangial
*   **S**ubendothelial
*   **I**ntramembranous

| Location of Deposit | Description | Associated Glomerular Diseases |
| :--- | :--- | :--- |
| **Subepithelial** | Located between the podocytes and the glomerular basement membrane. Often appear as "humps" or "spikes". | Acute post-streptococcal glomerulonephritis (humps), Membranous glomerulonephritis (spikes and domes) |
| **Subendothelial** | Located between the endothelial cells and the glomerular basement membrane. Highly accessible to circulating inflammatory cells. | [[Diffuse proliferative glomerulonephritis]] (e.g., [[Lupus nephritis]] Class IV causing "wire loop" lesions), Membranoproliferative glomerulonephritis type I |
| **Mesangial** | Trapped within the mesangial matrix surrounded by mesangial cells. | [[IgA nephropathy]], Systemic lupus erythematosus |
| **Intramembranous** | Embedded directly within the lamina densa of the glomerular basement membrane. | Membranoproliferative glomerulonephritis type II (Dense deposit disease) |

#### 4. Diagnostic Evaluation 
The definitive diagnosis of immune-complex mediated glomerulonephritis relies on advanced microscopic techniques:

*   **Immunofluorescence Microscopy (IFM):** 
    *   **Granular Pattern:** The hallmark of classic immune complex disease is a **granular** (often described as "lumpy-bumpy") pattern of fluorescence, representing irregular clumps of antigen-antibody complexes containing [[IgG]], [[IgM]], [[IgA]], and/or complement C3.
    *   **Linear Pattern:** Represents antibodies bound uniformly to the glomerular basement membrane (e.g., anti-GBM nephritis / [[Goodpasture syndrome]]).
*   **Electron Microscopy (EM):** Essential for identifying the precise ultrastructural location of electron-dense deposits (e.g., subepithelial, subendothelial, or mesangial).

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
