---
status: pending
tags: []
subject: Pharmacology
topic: Drugs Acting On Skin And Mucous Membrane
up: 1348
---

# calcipotriol

*Please note: While the core mechanisms of this drug (such as inducing apoptosis in keratinocytes and regulating skin inflammation) are directly derived from the provided sources, additional standard pharmacological details (including specific pharmacokinetics, adverse effects, and application guidelines) have been supplemented from outside of the given sources to provide a comprehensive, exam-ready review. You may want to independently verify the outside information.*

### Calcipotriol

#### Classification & Overview
*   **Drug Class:** Topical Vitamin D analogue.
*   **Target Organ:** Skin and mucous membranes.
*   **Primary Indication:** Management of dermatological disorders, most notably [[psoriasis]]. 

#### Mechanism of Action
Calcipotriol exerts its therapeutic effects through a multi-step process targeting epidermal cells and local immune responses:
1.  **Receptor Binding:** It binds to intracellular Vitamin D receptors (VDR) located in the [[epidermis]] *(outside source)*.
2.  **Induction of Apoptosis:** It directly induces [[apoptosis]] (programmed cell death) in abnormally proliferating psoriatic keratinocytes, which helps clear the thickened skin plaques.
3.  **Immunomodulation:** It plays a significant role in the regulation of skin inflammation, damping down the local immune overdrive seen in psoriatic lesions.
4.  **Cellular Differentiation:** It promotes the normal maturation and differentiation of [[keratinocytes]], restoring normal skin barrier function *(outside source)*.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of Calcipotriol binding to intracellular Vitamin D receptors, leading to the regulation of skin inflammation and induced apoptosis in psoriatic keratinocytes

#### Clinical Uses
| Indication | Clinical Context |
| :--- | :--- |
| **Mild to Moderate Plaque Psoriasis** | Used as a first-line topical agent to reduce scaling, erythema, and plaque thickness. |
| **Combination Therapy** | Frequently combined with topical [[Topical and Systemic Corticosteroids\|corticosteroids]] (e.g., betamethasone) to enhance efficacy and reduce local skin irritation *(outside source)*. |

#### Pharmacokinetics *(Outside Source)*
*   **Absorption:** Minimal systemic absorption through the stratum corneum (usually <1%). This targeted local action drastically reduces the risk of systemic toxicity compared to administering natural [[Vitamins (Fat Soluble - A, D, E, K)|calcitriol]].
*   **Metabolism:** Any fraction that is systemically absorbed is rapidly metabolized locally in the skin and the liver into inactive metabolites.
*   **Excretion:** Eliminated primarily via the biliary route.

#### Adverse Effects *(Outside Source)*
While generally safe and well-tolerated, Calcipotriol can cause localized reactions:
1.  **Local Skin Irritation:** The most common side effect, presenting as burning, stinging, or peeling at the application site.
2.  **Erythema and Pruritus:** Redness and itching around the treated psoriatic plaques.
3.  **Systemic Effects (Rare):** Excessive overuse (applying >100g/week) or application under occlusive dressings can rarely lead to systemic absorption, causing [[hypercalcemia]] and hypercalciuria.

#### Contraindications and Precautions *(Outside Source)*
*   **Calcium Metabolism Disorders:** Contraindicated in patients with pre-existing hypercalcemia or vitamin D toxicity.
*   **Sensitive Skin Areas:** Avoid application to the face, groin, or skin folds (intertriginous areas) due to a high risk of severe irritation. 
*   **Post-Application Care:** Patients must wash their hands thoroughly after application to prevent inadvertent transfer to the eyes or face.

#### Easy-to-Remember Mnemonic
Remember **"CALCI"** for Calcipotriol:
*   **C**ells die (Induces apoptosis in psoriatic keratinocytes)
*   **A**nti-inflammatory (Regulates skin inflammation)
*   **L**ocal application (Topical therapy for psoriasis)
*   **C**alcium analogue (Synthetic Vitamin D analogue)
*   **I**nhibits proliferation (Halts the overgrowth of skin plaques)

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
