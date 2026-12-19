---
status: pending
tags: []
subject: Pharmacology
topic: Drugs Acting On Skin And Mucous Membrane
up: 1347
---

# Drugs for psoriasis

### Classification of Drugs for Psoriasis

[[Psoriasis]] is a chronic inflammatory skin condition characterized by hyperproliferation of [[keratinocytes]] and immune system dysregulation. The pharmacological management is broadly divided into topical agents for mild-to-moderate disease, and systemic or biological agents for severe or refractory cases.

> [!warning] Diagram Alert
> flowchart showing the stepwise management of psoriasis progressing from topical agents to phototherapy, followed by traditional systemic immunosuppressants, and finally targeted biopharmaceuticals

---

### 1. Topical Agents
Topical therapies are the first-line treatment for localized, mild-to-moderate psoriasis.

*   **Corticosteroids**: 
    *   *Examples*: Betamethasone, [[hydrocortisone]].
    *   *Mechanism*: Potent anti-inflammatory and immunosuppressive actions. They inhibit the release of inflammatory mediators and immune cell activation. 
    *   *Clinical note*: Used for mild to moderate disease. Prolonged use requires caution to avoid skin atrophy and suppression of the hypothalamic-pituitary-adrenal axis.
*   **Vitamin D analogues**:
    *   *Examples*: [[Calcipotriol]], tacalcitol.
    *   *Mechanism*: Modulate inflammation, inhibit keratinocyte proliferation, and actively induce [[apoptosis]] in psoriatic keratinocytes. 
*   **Isotretinoin**:
    *   *Example*: [[Tazarotene]].
    *   *Mechanism*: Vitamin A derivatives that bind to nuclear receptors to modulate keratinocyte differentiation and reduce hyperproliferation.
*   **[[Keratolytics]]**:
    *   *Example*: Salicylic acid.
    *   *Mechanism*: Softens and removes thick psoriatic scales, enhancing the penetration of other topical drugs.
*   **Other Topical Agents**:
    *   *Examples*: Coal tar, dithranol (also known as anthralin).
    *   *Investigational*: Roflumilast, an oral PDE4 inhibitor typically used for COPD, is currently being studied as a topical treatment for psoriasis.

### 2. Systemic Immunosuppressants and Cytotoxic Agents
Used for severe, widespread, or refractory psoriasis.

*   **[[Methotrexate]]**:
    *   *Mechanism*: An antimetabolite that suppresses immunocompetent cells in the skin. It decreases the expression of cutaneous lymphocyte-associated antigen-positive T cells and endothelial cell E-selectin.
    *   *Clinical note*: Highly effective for moderate-to-severe disease. Often co-administered with folic acid to minimize toxicity.
*   **[[Cyclosporine]]**:
    *   *Mechanism*: A potent calcineurin inhibitor and immunosuppressant that suppresses T-cell activation. 
    *   *Clinical note*: A modified microemulsion formulation is FDA-approved for psoriasis, offering increased bioavailability and consistent absorption. The usual oral dosage is 2.5 to 5 mg/kg per day, typically given in two divided doses.
*   **Systemic Retinoids**:
    *   *Example*: Acitretin.
    *   *Mechanism*: Systemically modulates epidermal differentiation and suppresses inflammation.
*   **Miscellaneous/Off-label Systemic Agents**:
    *   **[[Dapsone]]**: Typically used for leprosy and dermatitis herpetiformis, it is highly useful in the off-label treatment of sterile (noninfectious) pustular psoriasis.

### 3. Biopharmaceuticals (Targeted Immunotherapies)
Biologics are reserved for patients with severe psoriasis who do not respond adequately to traditional systemic disease-modifying antirheumatic drugs (DMARDs) or who suffer from associated [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis|psoriatic arthritis]].

| Drug Class | Examples | Mechanism / Target |
| :--- | :--- | :--- |
| **Tumor Necrosis Factor alpha inhibitors (TNF-α)** | [[Adalimumab]], [[Etanercept]], [[Infliximab]] | Bind and neutralize TNF-α, downregulating the downstream inflammatory cascade driving psoriatic plaques. |
| **Interleukin inhibitors** | Ustekinumab, Secukinumab | Monoclonal antibodies that specifically target and neutralize interleukins (e.g., IL-12, IL-23, IL-17) involved in the pathogenesis of psoriasis. |

### 4. Phototherapy
*   **PUVA**: Combination therapy involving the systemic or topical administration of a photosensitizing agent called **Psoralen** followed by exposure to **Ultraviolet A (UVA)** radiation. This therapy cross-links DNA in epidermal cells, thereby slowing down the excessive proliferation of keratinocytes.

---

### Easy-to-Remember Mnemonic
To remember the major drug classes used in the treatment of Psoriasis, remember **"Psoriasis Makes Very Bad Red Skin Clear"**:
*   **P** = PUVA (Phototherapy)
*   **M** = Methotrexate (Systemic immunosuppressant)
*   **V** = Vitamin D analogues (Calcipotriol)
*   **B** = Biopharmaceuticals (Adalimumab, Secukinumab)
*   **R** = Retinoids (Acitretin, Tazarotene)
*   **S** = Salicylic acid (Keratolytics)
*   **C** = Corticosteroids / Cyclosporine / Coal tar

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
