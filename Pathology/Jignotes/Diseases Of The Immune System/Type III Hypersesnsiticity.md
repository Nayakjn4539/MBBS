---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 154
---

# Type III Hypersesnsiticity

# Type III Hypersensitivity (Immune Complex-Mediated)

[[Hypersensitivity|Type III hypersensitivity]] is an immune complex-mediated reaction induced by antigen-antibody complexes that produce tissue damage primarily through the activation of the [[complement system]]. It results from the failure of the immune system and phagocytic systems to effectively remove these complexes from the circulation. Unlike [[Type II hypersensitivity]], it is not tissue-specific and the clinical manifestations typically occur over a period of several hours or days.

### Etiology and Types of Antigens
The antigens that form the pathogenic immune complexes can be categorized as follows:
*   **Exogenous antigens:** Foreign proteins (e.g., antisera, drugs like penicillin), or proteins derived from infectious microbes (viruses, bacteria, fungi, parasites).
*   **Endogenous antigens (Autoantigens):** Self-antigens (e.g., nuclear antigens like [[DNA]] or RNA observed in [[systemic lupus erythematosus]]).

### Pathogenesis of Type III Hypersensitivity
The development of systemic immune complex disease is divided into three distinct phases:

**Phase 1: Formation of Immune Complexes**
*   The introduction of a protein antigen triggers an immune response.
*   The formation of [[antibodies]] (typically [[IgG]] or [[IgM]]) occurs approximately 1 week (7-12 days) after initial exposure.
*   These antibodies are secreted into the blood, where they react with the circulating [[antigen]] to form antigen-antibody complexes.

**Phase 2: Deposition of Immune Complexes**
*   While most large complexes are effectively cleared by [[macrophages]] in the [[spleen]] and liver, small- to medium-sized complexes formed under conditions of slight antigen excess are the most pathogenic and evade clearance.
*   These complexes deposit in [[blood vessels]]. Deposition is heavily favored in organs where blood is filtered at high pressure to form other fluids, such as the glomeruli (causing [[glomerulonephritis]]) and synovial joints (causing [[arthritis]]).

**Phase 3: Inflammation and Tissue Injury**
*   Once deposited, the Fc component of the [[antibody]] links with complement and activates the classical pathway of complement.
*   This generates anaphylatoxins (C3a, C5a) and the membrane attack complex.
*   **C3a** stimulates the release of [[histamine]] from mast cells, leading to increased vascular permeability and oedema.
*   **C5a** acts as a chemotactic agent, recruiting [[Leukocyte Classification#Neutrophils|neutrophils]] and macrophages to the site of deposition.
*   These accumulated [[Functions of Blood|leukocytes]] release proinflammatory cytokines and [[Lysosomes#Lysosomal Enzymes|lysosomal enzymes]], resulting in severe tissue destruction and characteristic fibrinoid necrosis of the vessel walls.

> [!warning] Diagram Alert
> Flowchart demonstrating the 3 phases of Type III Hypersensitivity: Immune complex formation in circulation, deposition in blood vessel walls, complement activation, and subsequent neutrophil-mediated tissue injury resulting in fibrinoid necrosis

### Clinical Examples and Manifestations
The clinical manifestations depend heavily on the site of immune complex deposition. Common sites include kidneys (glomerulonephritis), joints (arthritis), and small blood vessels ([[vasculitis]]).

**Easy-to-Remember Mnemonic for Type III Hypersensitivity Examples:**
*Remember the acronym **SHARP***
*   **S** - Serum sickness / SLE (Systemic lupus erythematosus - visceral lesions)
*   **H** - Henoch-Schonlein Purpura (HSP)
*   **A** - Arthus reaction
*   **R** - [[Reactive arthritis]]
*   **P** - Post-streptococcal glomerulonephritis (PSGN) / [[Polyarteritis nodosa]] (PAN)

#### 1. Systemic Immune Complex Disease
*   **Serum Sickness:** A classic systemic reaction historically seen after the administration of large amounts of foreign serum (e.g., immunized horse serum for diphtheria). It typically manifests 10 to 14 days after exposure with [[fever]], arthralgias, lymphadenopathy, and skin rash. A chronic form can result from repeated or prolonged exposure to an antigen.
*   **Systemic Lupus Erythematosus (SLE):** A systemic autoimmune disease where persistent antibody responses to nuclear autoantigens lead to circulating immune complexes that deposit in kidneys, skin, and joints.
*   **Polyarteritis Nodosa (PAN):** A systemic necrotizing vasculitis involving small and medium-sized muscular arteries, which can be associated with hepatitis B antigen.

#### 2. Localized Immune Complex Disease
*   **Arthus Reaction:** A localized area of [[tissue necrosis]] resulting from acute immune complex vasculitis. It occurs when an antigen is injected into the skin of a previously sensitized individual who already has preformed circulating antibodies. Immune complexes rapidly form at the site of injection, leading to localized oedema, [[haemorrhage]], and ulceration.

### Key Morphological Hallmark
The classic histopathological lesion of Type III hypersensitivity is **fibrinoid necrosis**. Under the microscope, the affected blood vessels show a brightly eosinophilic, smudgy, pink proteinaceous deposition (fibrin-like material) in the vessel wall, accompanied by an intense infiltrate of neutrophils and microthrombi within the vessel lumen.

### Summary of Distinguishing Features

| Feature | Description |
| :--- | :--- |
| **Immune Mechanism** | IgG and IgM antibodies binding to soluble antigens to form circulating immune complexes |
| **Nature of Antigen** | Soluble exogenous antigens or endogenous autoantigens (not tissue-bound initially) |
| **Key Mediators** | Complement system (C3a, C5a), neutrophils, macrophages, lysosomal enzymes |
| **Onset** | Usually takes hours to days (e.g., 10-14 days for serum sickness) |
| **Classic Histology** | Fibrinoid necrosis of vessels, vasculitis, microthrombi |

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
