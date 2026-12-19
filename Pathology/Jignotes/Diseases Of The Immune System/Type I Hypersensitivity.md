---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 152
---

# Type I Hypersensitivity (Immediate Hypersensitivity)

**Type I hypersensitivity** (also known as **immediate hypersensitivity** or **anaphylactic reaction**) is a rapidly developing immunologic reaction occurring in a previously sensitized individual. It is triggered by the binding of an **allergen** to **IgE antibodies** present on the surface of **mast cells** and **[[basophils]]**. 

### Etiology and Antigens
The antigens that elicit these reactions are termed **allergens**. They are typically exogenous environmental substances, such as:
*   **Pollen** and **moulds**
*   **House dust mites**
*   **Animal dander**
*   **Foods** (e.g., peanuts, shellfish)
*   **Drugs** (e.g., penicillin)
*   **Insect venom** (e.g., bee stings).

### Pathogenesis and Mechanism
The pathogenesis of **Type I hypersensitivity** is divided into distinct phases: the initial sensitization, followed by an immediate reaction upon re-exposure, and often a late-phase reaction. 

> [!warning] Diagram Alert
> Flowchart depicting the mechanism of Type I hypersensitivity, showing initial allergen exposure, Th2 cell activation, IgE production, mast cell sensitization, and subsequent degranulation upon re-exposure

#### 1. Sensitization Phase
*   **Initial Exposure:** The host is exposed to the **allergen**.
*   **Th2 Activation:** The antigen is presented to **[[T lymphocytes]]**, which differentiate into **Th2 cells**.
*   **Cytokine Release:** **Th2 cells** secrete specific **[[Cytokines|cytokines]]**, mainly **[[Interleukins|IL-4]]**, **IL-5**, and **IL-13**.
*   **Class Switching:** **IL-4** and **IL-13** stimulate **[[B lymphocytes]]** to undergo class switching and produce **IgE antibodies** specific to the allergen.
*   **Sensitization:** The **IgE antibodies** bind strongly to high-affinity Fc receptors on the surface of **mast cells** (in tissues) and **basophils** (in blood). The individual is now "sensitized".

#### 2. Immediate Phase (Early Phase)
*   **Re-exposure:** The sensitized individual is re-exposed to the same **allergen**.
*   **Cross-linking:** The **allergen** cross-links the bound **IgE antibodies** on the **mast cells**.
*   **Degranulation:** This triggers rapid degranulation and release of primary (preformed) and secondary (newly synthesized) mediators within minutes.
*   **Mediators:**
    *   *Preformed:* **[[Histamine]]** (earliest released, causes vasodilation and increased vascular permeability), **Proteases**, and **Tryptase**.
    *   *Newly Synthesized:* **[[Prostaglandins]]** and **[[Leukotrienes]]** (especially LTC4, LTD4, LTE4, which cause intense bronchospasm and increased vascular permeability).
*   **Clinical Effect:** Vasodilation, vascular congestion, tissue edema, smooth muscle contraction, and increased mucus secretion.

#### 3. Late-Phase Reaction
*   **Timing:** Develops 2 to 24 hours after the immediate reaction.
*   **Cellular Infiltrate:** Characterized by recruitment of **[[Neutrophil Structure and Function|eosinophils]]**, **[[Leukocyte Classification#Neutrophils|neutrophils]]**, and **[[T cells]]**.
*   **Role of Eosinophils:** **Epithelial cells** and **mast cells** release **Eotaxin** and **RANTES**, recruiting **eosinophils**. **Eosinophils** contain **Major basic protein** and **Eosinophilic cationic protein**, which are highly toxic to **epithelial cells** and promote sustained inflammation and tissue damage. 

### Clinical Manifestations
**Type I hypersensitivity** reactions can present as localized atopic disorders or as a severe, life-threatening systemic condition.

| **Clinical Type** | **Examples / Manifestations** |
| :--- | :--- |
| **Systemic Type I Hypersensitivity (Anaphylaxis)** | **Anaphylactic shock** secondary to **antibiotics** (e.g., penicillin), **bee stings**, **foreign proteins** (e.g., antisera), or food allergies. Manifests with systemic vasodilation, profound hypotension (shock), laryngeal edema, and extreme bronchoconstriction. |
| **Localized Type I Hypersensitivity (Atopy)** | **[[Bronchial asthma]]** (extrinsic), **[[Allergic rhinitis]]** (hay fever), **Allergic conjunctivitis**, **[[Urticaria]]** (hives), **[[Atopic dermatitis]]** (eczema), and **Allergic gastroenteritis**. |

### Diagnosis
The diagnosis of **Type I hypersensitivity** and atopic states involves:
*   Typical clinical history and physical examination.
*   **Skin-prick testing** (introducing a tiny amount of allergen to observe local wheal and flare).
*   Measuring specific **[[IgE]]** levels in the serum.

---
**Fun Mnemonic:**
To remember the common examples and features of **Type I hypersensitivity**, remember **ABCD**:
*   **A** - **Atopy** / **[[Anaphylaxis]]** / **[[Asthma]]** 
*   **B** - **Bronchial asthma**
*   **C** - **Casoni's test** (used for hydatid cyst)
*   **D** - **Drug allergy** (immediate response)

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
