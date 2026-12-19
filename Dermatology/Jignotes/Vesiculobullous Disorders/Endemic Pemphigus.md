---
status: pending
tags: []
subject: Dermatology
topic: Vesiculobullous Disorders
up: 38
---


# Endemic Pemphigus (Fogo Selvagem)

### Overview
Endemic pemphigus, also known locally as **Fogo Selvagem** (Portuguese for "wild fire"), is a geographically restricted variant of [[pemphigus foliaceus]]. It is a chronic autoimmune blistering disease that primarily affects the skin, sparing the mucous membranes. 

### Epidemiology and Geography
Unlike sporadic pemphigus foliaceus, Fogo Selvagem is highly endemic to specific tropical and subtropical geographic pockets:
*   Primarily found in the rural, interior regions of **Brazil** and **Colombia**.
*   Also observed in parts of **North Africa** and other South American regions.
*   Predominantly affects young adults, children, and agricultural workers living in close proximity to rivers and forests.

### Etiopathogenesis and Triggers
The core pathophysiology is identical to pemphigus foliaceus, driven by IgG autoantibodies targeting the desmosomal cadherin protein, **desmoglein 1 (Dsg1)**. However, the induction of these autoantibodies is uniquely linked to environmental exposures in endemic areas:

*   **Vector-borne Cross-Reactivity:** Anti-desmoglein 1 autoantibodies have been shown to cross-react with the **sand fly salivary LJM11 antigen**. Bites from endemic sand flies act as an environmental trigger that induces an immune response, which mistakenly attacks the patient's own [[epidermis]] via molecular mimicry.
*   **Other Associated Vectors:** **Triatoma matogrossensis**, a species of kissing bug, has also been pathogenetically associated with Fogo Selvagem in South America.
*   **Chemical Triggers:** Evidence suggests that **chronic methyl mercury poisoning** may also serve as a trigger for the development of this disease.

> [!warning] Diagram Alert
> Pathogenesis of Fogo Selvagem showing cross-reactivity between sand fly salivary antigen LJM11 and epidermal desmoglein 1 leading to acantholysis

### Clinical Features
Because it shares the same target antigen as pemphigus foliaceus (desmoglein 1, which is expressed in the superficial epidermis but minimally in mucosa), the clinical presentation is strictly cutaneous.

*   **Primary Lesions:** Small, superficial **flaccid bullae** that are extremely fragile and rupture rapidly.
*   **Secondary Changes:** After the blisters rupture, they leave behind painful, moist erosions that tend to bleed easily. 
*   **Scale-Crusts:** Lesions rapidly evolve into generalized exfoliation with heavily adherent, hyperkeratotic scale-crusts (often described as resembling "corn flakes").
*   **Distribution:** Favors a seborrheic distribution initially (face, scalp, upper chest, and back) before becoming generalized.
*   **[[Pemphigus Vulgaris|Nikolsky's Sign]]:** **Positive**. Tangential pressure on clinically normal-appearing skin induces epidermal shearing and blister extension.
*   **Mucosal Sparing:** The oral mucosa and other mucous membranes are characteristically spared, which is a major differentiating factor from pemphigus vulgaris.

### Diagnosis and Investigations
The diagnostic workup mirrors that of other immunobullous disorders:

| Diagnostic Modality | Findings in Fogo Selvagem |
| :--- | :--- |
| **[[Tzanck Smear]]** | Reveals rounded, detached **acantholytic cells**. |
| **Histopathology** | Subcorneal or granular layer split (superficial acantholysis) forming an intraepidermal blister. |
| **Direct Immunofluorescence (DIF)** | Demonstrates a continuous, intercellular "fishnet" pattern of **[[IgG]]** and **C3** deposition restricted to the upper epidermis. |
| **Indirect Immunofluorescence (IIF) / [[Enzyme-Linked Immunosorbent Assay\|ELISA]]** | Detects circulating IgG autoantibodies directed specifically against **desmoglein 1**. |

### Treatment and Management
Management relies on suppressing the autoimmune response and managing the extensive skin barrier compromise.
*   **First-line Systemic Therapy:** Systemic **[[Topical and Systemic Corticosteroids|corticosteroids]]** (e.g., oral [[prednisolone]]) remain the cornerstone of therapy to rapidly control inflammation and blistering.
*   **Immunosuppressive Adjuvants:** Steroid-sparing agents such as **[[azathioprine]]**, **[[mycophenolate mofetil]]**, **[[cyclophosphamide]]**, or **[[methotrexate]]** are added to maintain long-term remission.
*   **Supportive Care:** Gentle wound care, infection prevention (due to loss of skin barrier), and maintenance of fluid/electrolyte balance.

### Mnemonic for Fogo Selvagem
Remember **FOGO**:
*   **F**oliaceus variant (subcorneal split)
*   **O**utdoors/occupational exposure (sand flies, kissing bugs)
*   **G**eographically isolated (Brazil, Colombia)
*   **O**nly skin (No mucosal involvement due to anti-desmoglein 1 specificity)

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
