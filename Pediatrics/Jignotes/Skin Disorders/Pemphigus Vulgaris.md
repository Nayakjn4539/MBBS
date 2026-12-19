---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 526
---

# Pemphigus Vulgaris

Pemphigus vulgaris is a chronic, potentially life-threatening autoimmune disease and the most common variant of the [[pemphigus]] group of bullous disorders, accounting for over 80% of pediatric cases.

#### Etiology and Pathogenesis
*   **Autoimmune Mechanism:** The condition is driven by the deposition of IgG autoantibodies directed against desmoglein 3 and desmoglein 1.
*   **Target Structure:** These target antigens are core components of desmosomes, which serve as the primary cell-to-cell adhesion molecules in the [[epidermis]].
*   **Histopathology:** The antigen-antibody interaction leads to acantholysis (the loss of intercellular connections between keratinocytes), resulting in intraepidermal blister formation.

> [!warning] Diagram Alert
> Illustration showing the layers of the epidermis, highlighting the desmosomes connecting keratinocytes and demonstrating the targeted attack by IgG autoantibodies causing acantholysis and intraepidermal clefting

#### Clinical Features
*   **Skin Lesions:**
    *   Patients typically present with flaccid bullae arising on clinically normal, non-erythematous skin.
    *   The blisters are extremely fragile and rupture easily, leaving behind raw, painful crusted erosions.
    *   **Common Sites:** Scalp, face, flexures, and the trunk.
*   **Mucosal Lesions:**
    *   Mucosal involvement is highly characteristic and antedates the cutaneous skin lesions in about 50% of patients.
    *   Eventually, 80–90% of affected patients develop severe oral lesions.
    *   These lesions characteristically present as painful erosions with ragged margins, often severely limiting oral intake.
*   **Diagnostic Clinical Signs:**
    *   **Bulla spread sign:** The intact blister extends laterally into normal skin when tangential pressure is applied to it.
    *   **[[Pemphigus Vulgaris|Nikolsky sign]]:** Gentle rubbing or shearing pressure on seemingly normal adjacent skin induces epidermal separation and new blister formation.

> **Mnemonic for Pemphigus Vulgaris:** **VULGARIS**
> *   **V** - Vesicles & flaccid bullae
> *   **U** - Ulcerations (oral painful erosions)
> *   **L** - Loss of adhesion (acantholysis)
> *   **G** - IgG autoantibodies
> *   **A** - Against desmoglein 1 and desmoglein 3
> *   **R** - Rupture easily (forming crusted erosions)
> *   **I** - Immunosuppressives are the mainstay of treatment
> *   **S** - Nikolsky sign and bulla spread sign positive

#### Management and Treatment
The management requires a prolonged course of therapy divided into an acute disease control phase and a prolonged asymptomatic maintenance phase.

**General and Supportive Measures**
*   **Counseling:** Educating caretakers about the chronicity of the disease and the strict necessity of continuing therapy even during the asymptomatic maintenance phase.
*   **Barrier nursing:** Implemented to prevent secondary, hospital-acquired skin infections.
*   **Wound Care:** Meticulous skin and mucosal care is required to augment healing and prevent bacterial superimposed infections.
*   **Homeostasis:** Continuous monitoring and maintenance of fluid and electrolyte balance, as severe epidermal loss mimics extensive burns and leads to massive fluid shifts.

**Specific Pharmacological Therapy**
*   **Systemic corticosteroids:** Form the cornerstone of therapy. They can be administered as daily oral doses or as monthly intravenous boluses for rapid disease control.
*   **Immunosuppressive adjuvants:** Used as steroid-sparing agents to minimize long-term corticosteroid toxicity while maintaining clinical remission. Common agents include:
    *   [[Azathioprine]]
    *   [[Methotrexate]]
    *   [[Cyclosporine]]
*   **Biologics:** Intravenous [[rituximab]] (an anti-CD20 monoclonal antibody) has also been used successfully for refractory cases or to induce prolonged remission.
*   **Maintenance:** Maintenance therapy must be continued rigorously for several months to prevent disease relapses.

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
