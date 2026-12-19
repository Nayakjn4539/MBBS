---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 530
---

# Urticaria and Angioedema

### Definition and Overview
[[Urticaria]] (commonly known as "hives") is a prevalent dermatosis affecting over 20% of people at some point in their lives, and is three times more common in atopic individuals. It is characterized by the sudden onset of short-lived, erythematous, intensely itchy swellings known as wheals. 
[[Angioedema]] is a closely related condition characterized by larger, non-erythematous swellings that typically affect the lips, tongue, or extremities. 

### Pathogenesis and Etiology
Both conditions are primarily a consequence of [[histamine]] release by mast cells in the skin. 
*   **Pathways**: Triggered either immunologically (via [[IgE]], autoimmune pathways, or [[complement pathways]]) or non-immunologically (by direct action of drugs or chemicals).
*   **Edema location**: 
    *   Urticaria: Localized [[edema]] confined to the dermis.
    *   Angioedema: Deeper edema involving both the dermis and the subcutis.

**Common Triggers of Urticaria and Angioedema**
Mnemonic: **PAIDS**
*   **P**hysical triggers (exercise, physical pressure)
*   **A**llergens (environmental allergens, specific foods)
*   **I**diopathic (by far the most common situation in children; no specific trigger identified) / **I**nfection (especially viral triggers in children)
*   **D**rugs (e.g., [[aspirin]], penicillin, ACE inhibitors, opiates, NSAIDs)
*   **S**unlight (causing solar urticaria)

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of mast cell degranulation leading to histamine release, vascular permeability, and subsequent dermal edema (wheal formation) vs subcutaneous edema (angioedema)

### Clinical Features
The clinical presentation can be dramatic but is usually self-limiting:
*   **Urticarial Lesions**: Start acutely as transient red raised blotches which expand and move around. Each individual lesion (wheal) typically clears completely within 24 to 48 hours leaving normal skin behind. Giant urticarial plaques with irregular borders can form rings that mimic [[erythema multiforme]].
*   **Angioedema Lesions**: Wheals are deeper, less evanescent, and generally not itchy. May affect the throat or tongue, which can be alarming to the patient but is rarely life-threatening (unless as part of [[anaphylaxis]]).
*   **Duration**: Acute episodes last from a few days to a few weeks. If symptoms persist for more than 6 weeks, the condition is classified as chronic urticaria, where an allergic etiology is rarely found.

### Clinical Variants
*   **Dermographism**: Linear wheals provoked by scratching or friction.
*   **Cholinergic urticaria**: Very small wheals triggered by heat, sweating, or emotion.
*   **Hereditary angio-oedema**: A distinct genetic disorder usually due to C1 esterase inhibitor deficiency (or loss of function). Attacks are severe and present with massive edema, abdominal pain, and vomiting. 

### Differential Diagnosis
| Feature | Urticaria | Angioedema | Erythema Multiforme |
| :--- | :--- | :--- | :--- |
| **Depth of Swelling** | Dermis | Dermis and Subcutis | [[Epidermis]] and Dermis |
| **Pruritus (Itch)** | Intensely itchy | Generally not itchy | May have burning/pain |
| **Appearance** | Erythematous, raised wheals | Pale pink, deep swelling | Target lesions with a purpuric/bullous center |
| **Duration of Individual Lesion**| Disappears in <24-48 hours | Slowly resolves over days | Fixed for 2-6 weeks |

### Diagnosis and Evaluation
*   **Clinical Diagnosis**: The diagnosis is largely based on a detailed clinical history and physical examination.
*   **History Taking**: Elicit an accurate description of the lesions. Ask if fluid comes out of the lesions (if fluid is present, it rules out urticaria and points to vesiculobullous disorders). Carefully trace events leading up to the rash to exclude drugs or food triggers. 
*   **Laboratory Tests**: Blood tests and skin prick tests are usually fruitless and unnecessary in the common idiopathic form seen in children.

### Management and Treatment
Treatment aims at symptom alleviation and addressing underlying triggers if known:
1.  **General Measures**: Attempt to remove known triggers or offending drugs. However, identifying a trigger is often difficult.
2.  **First-line Pharmacotherapy**:
    *   **Antihistamines**: Non-sedating H1-receptor antagonists (e.g., cetirizine, loratadine) given on a regular basis until the episode resolves are the mainstay of treatment. Dosages can be escalated in resistant cases.
3.  **Acute / Severe Exacerbations**:
    *   **Corticosteroids**: A short course of oral [[prednisolone]] is useful for acute angioedema or severe urticaria to rapidly reduce inflammation.
    *   **Intravenous Antihistamines**: e.g., IV chlorpheniramine in severe cases.
4.  **Life-Threatening Situations**:
    *   **Adrenaline ([[Epinephrine]])**: Indicated immediately if angioedema causes airway compromise or is part of systemic anaphylaxis.
5.  **Refractory or Chronic Autoimmune Cases**:
    *   Immunosuppressives: Medications such as [[methotrexate]], [[azathioprine]], and [[cyclosporine]].
    *   Targeted Therapies: Montelukast (a leukotriene receptor antagonist) or omalizumab (an anti-IgE monoclonal antibody) are utilized in highly recalcitrant patients.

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
