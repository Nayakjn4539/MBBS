---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 924
---

# Urticaria

Urticaria, commonly known as hives, is a localized cutaneous manifestation of [[Type I hypersensitivity]] (immediate hypersensitivity) or cutaneous anaphylaxis. It is a highly common dermatologic condition characterized by the sudden development of intensely pruritic, erythematous plaques, resulting from the rapid release of vasoactive mediators in the skin.

#### Pathogenesis
The underlying mechanism of urticaria is typically a [[Type I hypersensitivity reaction]] mediated by IgE antibodies and mast cells. 

*   **Sensitization Phase:** Initial exposure to an allergen elicits an immune response that favors TH2 cells. These cells stimulate the production of IgE antibodies by [[B lymphocytes]]. The IgE antibodies subsequently bind to high-affinity Fc receptors on the surface of tissue mast cells and circulating [[basophils]].
*   **Effector Phase:** Upon re-exposure, the allergen cross-links the bound IgE antibodies on the mast cells, triggering rapid cellular activation and degranulation.
*   **Mediator Release:**
    *   *Preformed mediators:* The most important is [[histamine]], which is released immediately and causes profound vasodilation and increased vascular permeability. 
    *   *Newly synthesized mediators:* Arachidonic acid metabolites (such as [[leukotrienes]] and [[prostaglandins]]) and various [[Cytokines|cytokines]] are produced, which sustain the [[Termination of Acute Inflammatory Response\|inflammatory response]] and recruit other cells.

> [!warning] Diagram Alert
> Flowchart demonstrating the sequence of Type I Hypersensitivity in Urticaria, starting from allergen exposure to IgE cross-linking on mast cells, mediator release, and resulting dermal edema and vasodilation

#### Clinical Presentation
*   **Wheal and Flare:** The classic lesion of cutaneous anaphylaxis is the wheal and flare reaction. The "wheal" is a raised, edematous, blanched central area, while the "flare" is the surrounding rim of erythema caused by vasodilation.
*   **Systemic Associations:** While often localized, urticaria can be part of a broader systemic anaphylaxis reaction. In severe cases, it may be accompanied by laryngeal edema, pulmonary bronchoconstriction, vomiting, abdominal cramps, and life-threatening hypotensive shock.
*   **Autoimmune Associations:** Urticaria can also manifest as a cutaneous lesion in systemic autoimmune diseases, such as [[systemic lupus erythematosus]] (SLE).

#### Morphologic Features 
The histologic changes in urticaria reflect the acute vascular events of immediate hypersensitivity. *(Note: Specific microanatomic descriptions of collagen spacing are supplemented from general dermatopathology principles to enhance the foundational knowledge provided in the sources).*

| Feature | Pathological Description |
| :--- | :--- |
| **Epidermis** | Typically normal; lacks significant primary epidermal changes such as acanthosis or parakeratosis. |
| **Dermis** | Exhibits prominent superficial dermal edema (seen microscopically as widened, clear spaces between collagen bundles). |
| **Blood Vessels** | Pronounced vascular congestion and vasodilation of the superficial dermal capillaries and venules. |
| **Inflammatory Infiltrate** | A sparse perivascular infiltrate is typically present. In the late-phase reaction (2 to 24 hours later), the infiltrate becomes richer in [[Neutrophil Structure and Function\|eosinophils]], [[Leukocyte Classification#Neutrophils\|neutrophils]], and [[T cells]]. |

#### Common Etiologic Triggers
The triggers for urticaria and related anaphylactic reactions can be exogenous or endogenous. 

*   **Parenteral Administration:** Antibiotics (most commonly penicillin), antisera (e.g., anti-tetanus serum), and anaesthetics.
*   **Environmental/Insect:** Bee stings, insect bites, and pollen.
*   **Ingested Allergens:** Food allergy triggered by peanuts, fish, shellfish, eggs, and cow's milk.

#### Mnemonic
To remember the common triggers and examples of **Type I Hypersensitivity** (including Urticaria), use **ABCD**:
*   **A**topy / **A**llergy / **A**naphylaxis (Food, pollen, asthma)
*   **B**ugs (Bee stings, insect bites)
*   **C**utaneous anaphylaxis (Urticaria, wheal and flare)
*   **D**rugs (Penicillin, antisera)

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
