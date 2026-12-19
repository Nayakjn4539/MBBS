---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Immunity
up: 493
---

# Inflammation

### Definition of Inflammation

Inflammation is a complex, localized, and systemic defensive response of the body to tissue injury, foreign substances, or microbial invasion. Its primary purpose is to destroy, dilute, or wall off the injurious agent, clear out necrotic cells, and set the stage for [[tissue repair]] and restoration of tissue homeostasis.

### The Cardinal Signs of Inflammation

The local clinical manifestations of acute inflammation are classically described using five Latin terms. 

**Mnemonic:** Remember the acronym **PRISH** to recall the English equivalents: **P**ain, **R**edness, **I**mmobility, **S**welling, **H**eat.

| Latin Term | English Translation | Pathophysiological Mechanism |
| :--- | :--- | :--- |
| **Rubor** | Redness | Vasodilation of local arterioles leading to increased local blood flow ([[hyperemia]]). |
| **Calor** | Heat | Increased blood flow transferring core body heat to the surface. |
| **Tumor** | Swelling | Increased capillary permeability causing leakage of protein-rich fluid (exudate) into the interstitial spaces. |
| **Dolor** | Pain | Chemical mediators (e.g., [[bradykinin]], [[prostaglandins]]) directly stimulating [[nociceptors]], and increased tissue pressure from edema. |
| **Functio laesa** | Loss of function / Immobility | Tissue damage, severe pain, and reflex muscle spasm limiting mobility. |

### Pathophysiology and Sequence of Events

The inflammatory response unfolds in a highly orchestrated sequence involving vascular and cellular alterations.

#### 1. Vascular Changes
*   **Vasodilation:** Local blood vessels dilate to increase blood flow to the site of injury.
*   **Increased Permeability:** Endothelial cells contract, allowing large quantities of fluid and proteins to leak into the [[Chemical acid-base buffer systems|interstitial fluid]].
*   **Interstitial Clotting:** The leakage of [[fibrinogen]] and other [[clotting factors]] leads to the clotting of fluid in the interstitial spaces. This creates a "walling off" effect that traps microbes and prevents the spread of infection.

#### 2. Cellular Events (Neutrophil and Macrophage Migration)
The migration of [[Functions of Blood|leukocytes]] (primarily [[Leukocyte Classification#Neutrophils|neutrophils]] and [[monocytes]]) from the bloodstream to the injured tissue follows a precise cascade:
*   **Chemotaxis:** Injured tissues and plasma factors release [[chemokines]], C5a (from the [[complement system]]), and [[leukotrienes]] that attract immune cells.
*   **Rolling Adhesion:** [[Cytokines]] stimulate the expression of selectins on the surface of local endothelial cells. Leukocytes loosely bind and roll along the vessel wall.
*   **Tight Binding:** Upregulation of intercellular adhesion molecule-1 (ICAM-1) allows for firm attachment of the leukocytes to the endothelium.
*   **Diapedesis (Extravasation):** Leukocytes squeeze through the gaps between endothelial cells to exit the blood vessel.
*   **Opsonization and Phagocytosis:** Invading bacteria are coated (opsonized) by IgG immunoglobulins and complement proteins. The coated bacteria bind to G-protein-coupled receptors on the phagocyte, triggering rapid [[endocytosis]] ([[Phagocytosis|phagocytosis]]) and the microbe-destroying respiratory burst.

> [!warning] Diagram Alert
> A flowchart illustrating the steps of leukocyte extravasation including rolling adhesion, tight binding, diapedesis, and migration toward chemokines

### Molecular Mediators of Inflammation

#### The Master Regulator: NF-ÎºB
The transcription factor known as nuclear factor-ÎºB (NF-ÎºB) plays the most pivotal role in orchestrating the inflammatory response at the genetic level.
*   **Resting State:** NF-ÎºB normally exists inactive in the cell cytoplasm, bound to the inhibitory protein IÎºBÎ±.
*   **Activation:** Noxious stimuli (e.g., viruses, oxidants, cytokines) trigger pathways that degrade IÎºBÎ±. 
*   **Gene Transcription:** The freed NF-ÎºB translocates to the nucleus, binding to DNA and inducing the transcription of numerous [[Type I Hypersensitivity Reaction#Inflammatory Mediators|inflammatory mediators]].
*   *Pharmacological Correlation:* Corticosteroids exert their potent anti-inflammatory effects by increasing the cellular production of IÎºBÎ±, thereby keeping NF-ÎºB locked in its inactive state.

#### Soluble Chemical Mediators
*   **[[Histamine]] & [[Serotonin]]:** Released from mast cells and [[basophils]]; induce rapid vasodilation and vascular permeability.
*   **Bradykinin:** Causes vasodilation, increases vascular permeability, and stimulates pain receptors.
*   **Prostaglandins & Leukotrienes:** Arachidonic acid derivatives that mediate fever, pain, and leukocyte chemotaxis.
*   **Cytokines (e.g., IL-1Î², IL-6, TNF-Î±):** Produced by [[macrophages]] and other immune cells to amplify both local and systemic immune responses.

### Systemic Responses to Inflammation

When local inflammation is severe, cytokines escape into the systemic circulation, causing widespread physiological adaptations:
1.  **[[Fever]]:** Toxins (like [[Septic Shock|endotoxin]]) stimulate macrophages to release endogenous pyrogens (IL-1Î², IL-6, TNF-Î±). These travel to the organum vasculosum of the lamina terminalis (OVLT) and the preoptic area of the [[Adrenal Gland\|hypothalamus]] to reset the body's thermostat.
2.  **[[Acute Phase Proteins]]:** The liver rapidly alters its protein synthesis, increasing the concentration of acute phase reactants such as [[C-Reactive Protein#C-Reactive Protein|C-reactive protein]] ([[C-Reactive Protein|CRP]]) by at least 25%. CRP aids in activating monocytes and the complement system.
3.  **[[Leukocytosis]]:** The bone marrow is stimulated by circulating cytokines and colony-stimulating factors to drastically increase the production and release of neutrophils.
4.  **Metabolic Changes:** Inflammation induces a negative nitrogen balance, somnolence (lethargy/sleepiness), and loss of appetite to redirect energy toward immune defense and tissue repair.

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
