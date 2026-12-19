---
status: pending
tags: []
subject: Dermatology
topic: Vesiculobullous Disorders
up: 41
---
# Mucous Membrane Pemphigoid

### Terminology and Overview

Mucous Membrane Pemphigoid (MMP) is a rare, chronic autoimmune subepidermal blistering disorder that predominantly affects the mucous membranes. Because of its hallmark tendency to heal with scarring, it is most commonly referred to as Cicatricial Pemphigoid (CP). 

Other historical or alternative names include:
*   Benign Mucosal Pemphigoid
*   Ocular pemphigus
*   Essential shrinkage of the conjunctiva

MMP encompasses a group of immunologically distinct immunobullous diseases characterized by blistering and subsequent fibrosis/scarring.

---

### Epidemiology

*   **Age of Onset:** Typically occurs in the elderly population.
*   **Gender Predilection:** More common in women, with a female-to-male ratio of approximately 2:1.

---

### Pathogenesis

MMP is mediated by autoantibodies directed against various protein components of the basement membrane zone (BMZ) that anchor the epidermis to the dermis. 

*   **Target Antigens:** The most clinically significant target is laminin, specifically anti-laminin 332 autoantibodies. Laminin is normally present in both the lamina lucida and lamina densa layers of the BMZ.
*   **Mechanism:** Antibody binding leads to complement activation, an inflammatory cascade, and ultimately the separation of the epithelium from the underlying connective tissue, leading to subepithelial blister formation and subsequent scarring.

---

### Clinical Features

The disease is characterized by evanescent vesicles that rupture very quickly, leaving behind painful erosions and ulcers. 

#### 1. Oral Involvement (90% of patients)
The oral mucosa is the most frequently affected site and may be the *only* affected site for years before the disease progresses.
*   **Desquamative gingivitis:** This is often the initial presenting sign. It presents as a diffuse erythema of the marginal and attached mucosa, associated with severe mucosal desquamation and pain. 
*   **Fragility:** The mucosa is extremely fragile and readily peels away in response to minor mechanical pressure, such as a gentle stream of air from a dental air hose or rubbing with a cotton-tipped applicator.
*   **Sites:** The gingivae are almost always involved (lingual surfaces are affected less regularly). Other commonly involved structures include the palate, [[tongue]], and tonsillar pillars.

#### 2. Ocular Involvement (66% of patients)
*   Involves the conjunctiva and leads to cicatrising (scarring) conjunctivitis. 
*   Without aggressive treatment, the chronic scarring can lead to symblepharon (adhesion of the eyelid to the eyeball), entropion (inward turning of the eyelid), trichiasis (inward turning of eyelashes), and ultimately blindness.

> [!warning] Diagram Alert
> A clinical photograph showing desquamative gingivitis with bright red, peeling gums alongside a corresponding image of ocular cicatricial pemphigoid demonstrating conjunctival scarring and symblepharon

> **Mnemonic for MMP hallmark features:** **COPS**
> **C**onjunctiva involvement (risk of blindness)
> **O**ral mucosa (Desquamative gingivitis)
> **P**eeling mucosa (Fragile, evanescent vesicles)
> **S**carring (Cicatricial nature)

---

### Diagnosis

Diagnosis relies on a combination of clinical findings and tissue analysis.
*   **Biopsy:** Conjunctival biopsies and buccal biopsies are performed on perilesional tissue. 
*   **Histopathology:** Shows a subepidermal split/blister.
*   **Direct Immunofluorescence (DIF):** Demonstrates a linear deposition of IgG, IgA, and/or C3 along the basement membrane zone.
*   **Serology:** Enzyme-linked immunosorbent assays (ELISA) can be used to detect specific circulating antibodies, such as anti-laminin 332 autoantibodies.

---

### Differential Diagnosis

| Disease | Distinguishing Features |
| :--- | :--- |
| **[[Pemphigus Vulgaris]]** | Flaccid bullae with intraepidermal (suprabasal) split. Oral erosions are nearly universal but typically *do not* heal with scarring. DIF shows an intercellular "fish-net" pattern. |
| **[[Bullous Pemphigoid]]** | Tense, large bullae predominantly on the skin (trunk, flexures). Oral and mucosal lesions are infrequent. Does not typically scar. |
| **[[Lichen Planus]]** | Can also present as desquamative gingivitis or with a lacy white pattern (Wickham striae) on the buccal mucosa. Lacks the specific BMZ autoantibodies seen in MMP. |
| **[[Recurrent Aphthous Stomatitis]]** | Discrete, recurrent painful oral ulcers with an erythematous halo. Does not cause diffuse desquamative gingivitis or scarring conjunctivitis. |

---

### Treatment

Treatment must be tailored to the severity of the disease and the specific sites involved. The primary goal is to halt the inflammatory process and prevent irreversible scarring, particularly in the eyes and airway.

#### Local/Topical Therapy
*   **Tacrolimus ointment:** Used for treating refractory inflammatory ocular surface diseases and localized oral mucosal lesions.
*   Potent topical corticosteroids (e.g., in an Orabase) for oral lesions.

#### Systemic Therapy
For rapidly progressive or sight-threatening disease, aggressive systemic immunosuppression is required:
*   **Immunosuppressants:** [[Mycophenolate mofetil]] is frequently used as a steroid-sparing agent.
*   **Cytotoxics:** Pulsed intravenous cyclophosphamide is indicated for severe, recalcitrant, or sight-threatening ocular inflammatory disease.
*   **Biotherapies:** 
    *   Targeted monoclonal antibodies like [[rituximab]] (anti-CD20).
    *   [[Immunoglobulins|Intravenous immunoglobulins]] (IVIG) and [[interferons]] can be used in complex, refractory cases.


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
