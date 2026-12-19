---
status: pending
tags: []
subject: Microbiology
topic: Immunology
up: 388
---

### Type III Hypersensitivity Reaction

**Type III hypersensitivity reactions** occur as a result of the excess formation of immune complexes (also known as Ag-Ab complexes) within the body. This type of hypersensitivity is classified as an immediate-type reaction because it depends on the direct interaction between an [[antigen]] and circulating humoral [[Antibody]]. Under normal physiological conditions, these immune complexes are rapidly cleared through the activation of the [[complement system]]. They are either directly phagocytosed by [[macrophages]] and [[monocytes]] or bound to red blood cells and carried to the liver and [[spleen]] for destruction. However, when produced in large excess, these complexes evade normal clearance mechanisms and initiate a destructive [[Termination of Acute Inflammatory Response|inflammatory response]] leading to severe tissue injury.

#### Pathogenesis of Systemic Immune Complex Disease

The pathogenesis of generalized Type III hypersensitivity is divided into three sequential phases:

1. **Phase I: Formation of Soluble Immune Complexes**
   The entry of a large dose of an antigen into the body triggers a robust immune response. These antigens can be exogenous (e.g., bacteria and viruses) or endogenous (e.g., [[DNA]]). The circulating antigens bind with Antibody to form small-sized, soluble Ag-Ab complexes in the circulation. 

2. **Phase II: Immune Complex Deposition**
   Instead of being cleared, the circulating immune complexes begin to deposit in various vulnerable tissues. They have a particularly high affinity for the walls of [[blood vessels]] (causing [[vasculitis]]), the glomerular basement membrane (causing [[glomerulonephritis]]), and the synovial membrane (causing [[arthritis]]).

3. **Phase III: Immune Complex-Mediated Inflammation**
   Once deposited, the immune complexes fix and activate the complement system, initiating a severe localized inflammatory reaction. This complement activation leads to the recruitment of inflammatory cells. Furthermore, the activation of the Hageman factor triggers the production of kinin, which subsequently causes profound vasodilatation and [[edema]].

> [!warning] Diagram Alert
> mechanism of systemic type III hypersensitivity reaction showing phase I antigen in circulation and immune complex formation, phase II immune complex deposition in tissues, and phase III immune complex-mediated inflammation with complement activation and neutrophil recruitment

#### Classification of Type III Reactions

Depending on the site and extent of the antigen exposure, Type III hypersensitivity is classified into two major forms:

*   **Localized Type III Reaction (Arthus Reaction)**
    *   *Definition:* An Arthus reaction is a localized area of [[tissue necrosis]] resulting from acute vasculitis due to intense immune complex deposition at the exact site of antigen inoculation.
    *   *Mechanism:* It typically occurs when an antigen is injected into the skin (intradermally) of a previously immunized host who already possesses high circulating levels of preformed Antibody against that antigen. The circulating Antibody quickly bind to the injected antigen in the dermis, forming local immune complexes that fix complement and trigger localized inflammation.

*   **Generalized Type III Reaction (Systemic)**
    *   *Definition:* This form occurs when a large dose of antigen enters the bloodstream, creating widespread circulating immune complexes that deposit systemically, initiating inflammatory reactions in various distant organs.
    *   *Classic Example:* serum sickness is a prime example of this generalized reaction.

#### Clinical Manifestations and Associated Diseases

| Disease / Clinical Condition | Mechanism / Target Tissue |
| :--- | :--- |
| **serum sickness** | A generalized, systemic deposition of immune complexes throughout the body leading to widespread inflammation. |
| **[[Systemic lupus erythematosus]] (SLE)** | Deposition of circulating immune complexes (such as anti-DNA antibodies) along the glomerular basement membrane, leading to progressive kidney damage and systemic symptoms. |
| **Post-streptococcal glomerulonephritis** | Ag-Ab complexes formed from a previous streptococcal infection lodge directly on the glomerular basement membrane. |
| *[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]]** | Sustained deposition of immune complexes within the synovial membrane of the joints. |

> **💡 Mnemonic to remember the 4 types of Hypersensitivity:**
> **ACID**
> *   **A** - **A**naphylactic (Type I)
> *   **C** - **C**ytotoxic (Type II)
> *   **I** - **I**mmune Complex (Type III)
> *   **D** - **D**elayed cell-mediated (Type IV)
>
> **💡 Mnemonic for key Type III Diseases:**
> **S**ome **A**utoimmune **R**eactions **G**et **S**ystemic
> *   **S**erum sickness
> *   **A**rthus reaction
> *   **R**heumatoid arthritis
> *   **G**lomerulonephritis (e.g., Post-streptococcal)
> *   **S**ystemic lupus erythematosus (SLE)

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
