---
status: pending
tags: []
subject: Dermatology
topic: Vesiculobullous Disorders
up: 37
---

# Pemphigus Erythematosus

### Pemphigus Erythematosus (Senear-Usher Syndrome)

#### Overview
*   **Pemphigus erythematosus**, also known as **Senear-Usher syndrome**, is a rare autoimmune blistering skin disease. 
*   It is generally recognized as a localized variant of **[[pemphigus foliaceus]]**.
*   The condition is unique because it clinically and immunologically exhibits overlapping features of both **[[pemphigus]]** and **[[Systemic Lupus Erythematosus|lupus erythematosus]]**.

#### Clinical Features
*   **Morphology**: The condition presents with dry, hyperkeratotic, and scaly lesions. While it may appear similar to **seborrhea**, the scales in pemphigus erythematosus are *diffuse and not greasy*. 
*   **Distribution**: Lesions characteristically localize on the face, specifically occupying the **malar region** or "butterfly area." Because of this distribution and scaling, it heavily simulates the butterfly rash of **lupus erythematosus**.
*   **Mucosal involvement**: Similar to **pemphigus foliaceus**, mucosal membranes are typically spared.

#### Investigations and Diagnosis
The diagnosis relies on a combination of cytological, histopathological, and immunological findings that bridge both pemphigus and lupus.

| Diagnostic Modality | Characteristic Findings |
| :--- | :--- |
| **[[Tzanck Smear]]** | Demonstrates the presence of **acantholytic cells** (degenerating, rounded prickle cells with a large nucleus), identical to the findings in **[[pemphigus vulgaris]]**. |
| **Histopathology** | Identical to **pemphigus foliaceus**. Shows a subcorneal, acantholytic blister (cleavage near the **[[granular layer]]**) accompanied by a minimal to moderate eosinophilic infiltrate. |
| **Direct Immunofluorescence (DIF)** | 1. Immunofluorescence is positive at the site of **acantholysis** near the **granular layer**.<br>2. Deposition of **[[IgG]]** and **C3** is seen within the **intercellular space** (characteristic of pemphigus).<br>3. *Distinctive finding:* Concomitant deposition of **IgG** and **[[Complement System\|complement]]** at the **[[dermo-epidermal junction]]** (**DEJ**) (characteristic of lupus). |
| **Indirect Immunofluorescence (IIF)** | 1. Positive for circulating **pemphigus antibody**.<br>2. Positive for circulating **antinuclear antibodies** (**[[Autoimmune Diseases\|ANA]]**). |

> [!warning] Diagram Alert
> Microscopic and immunofluorescent illustration showing a subcorneal blister with intercellular IgG and C3 deposition in the upper epidermis, combined with a linear band of IgG and complement at the dermo-epidermal junction

#### Treatment Principles
The treatment mirrors the management of other autoimmune blistering diseases in the pemphigus group, tailored to the severity of the disease.
*   **Systemic Corticosteroids**: High doses of systemic steroids (e.g., **[[prednisolone]]** or **[[dexamethasone]]**) serve as the mainstay of therapy to induce clinical remission.
*   **Immunosuppressive Adjuvants**: Drugs like **[[azathioprine]]**, **[[cyclophosphamide]]**, or **[[methotrexate]]** are added as steroid-sparing agents to minimize long-term corticosteroid toxicity.
*   **Sun Protection**: Due to the lupus-like features and potential for photosensitivity, sunscreens and sun avoidance are highly recommended.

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
