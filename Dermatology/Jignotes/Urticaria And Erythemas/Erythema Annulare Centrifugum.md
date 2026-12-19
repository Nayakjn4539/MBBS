---
status: pending
tags: []
subject: Dermatology
topic: Urticaria And Erythemas
up: 188
---

# Erythema Annulare Centrifugum

*Note: The provided sources primarily contain reference citations and figure captions regarding erythema annulare centrifugum. Therefore, the detailed pathophysiology, clinical features, and general management outlined below rely on external medical expertise, which you may want to independently verify. The specific facts derived directly from the sources—such as its paraneoplastic potential, resemblance to erythema gyratum repens, and response to tacrolimus—are cited accordingly.*

### **Overview of Erythema Annulare Centrifugum**
Erythema annulare centrifugum (EAC) is a chronic, reactive inflammatory cutaneous disorder classified under the figurate erythemas. It is characterized by annular, polycyclic, or arcuate erythematous plaques that slowly expand centrifugally with central clearing. 

### **Etiology and Pathogenesis**
The exact pathogenesis of EAC is believed to be a hypersensitivity reaction to various underlying triggers, though a vast majority of cases remain idiopathic. 

*   **Infections:** 
    *   *Fungal:* [[Tinea pedis]], [[candidiasis]].
    *   *Viral:* [[Epstein-Barr virus]], [[Molluscum contagiosum]].
    *   *Bacterial & Parasitic:* Streptococcus, Ascaris.
*   **Medications:** Antimalarials, NSAIDs, antibiotics (e.g., penicillin), and biologics.
*   **Malignancy:** Can occur as a paraneoplastic eruption associated with underlying solid tumors or hematologic malignancies. In this context, it can sometimes closely simulate erythema gyratum repens.
*   **Other Conditions:** Thyroid disorders, [[Chronic Liver Disease|liver disease]], and pregnancy.

*Mnemonic for EAC Triggers:* **T R I P**
*   **T** - **T**umors (paraneoplastic eruption)
*   **R** - **R**x (Medications/Drugs)
*   **I** - **I**nfections (Dermatophytes, viruses, bacteria)
*   **P** - **P**regnancy / **P**rimary (Idiopathic)

### **Clinical Presentation**
The disease typically begins as a small, firm pink-to-red erythematous papule that gradually expands outward over weeks, forming a ring. The central area clears, leaving a slightly hyperpigmented or normal-appearing center.

1.  **Distribution:** Most commonly affects the thighs, legs, buttocks, and trunk. Sparing of the face, palms, and soles is typical.
2.  **Growth rate:** Lesions spread centrifugally at a slow rate of a few millimeters per day.
3.  **Symptoms:** Often asymptomatic, but mild to moderate pruritus may be present depending on the variant.

### **Clinical and Histological Variants**
Erythema annulare centrifugum presents in two distinct clinicopathologic forms: superficial and deep.

| Feature | Superficial EAC | Deep EAC |
| :--- | :--- | :--- |
| **Clinical Appearance** | Has a characteristic "trailing scale" (scale is located just inside the advancing erythematous edge). | No scale present. Edges are firm, elevated, and indurated. |
| **Epidermal Changes** | Spongiosis, parakeratosis, and mild hyperkeratosis. | Epidermis is typically normal. |
| **Dermal Infiltrate** | Superficial perivascular infiltrate (classic "coat-sleeve" pattern of [[lymphocytes]]). | Deep and superficial perivascular infiltrate with a "coat-sleeve" pattern. |
| **Pruritus** | Frequently present. | Usually absent. |

> [!warning] Diagram Alert
> Cross-sectional drawing of the skin showing the histological difference between superficial EAC with a trailing scale and epidermal spongiosis versus deep EAC with a deep "coat-sleeve" perivascular lymphocytic infiltrate without epidermal changes

### **Diagnosis and Differential Diagnosis**
Diagnosis is primarily clinical, supported by a skin biopsy to rule out mimicking conditions.

*   **[[Tinea corporis]]:** Features a leading scale (at the outermost advancing edge), unlike the trailing scale of superficial EAC. Potassium hydroxide (KOH) preparation will show fungal hyphae.
*   **Erythema gyratum repens:** A paraneoplastic condition with rapid expansion (up to 1 cm/day) and a concentric "wood-grain" appearance. EAC can occasionally simulate this pattern and must be differentiated.
*   **[[Granuloma annulare]]:** Lacks scale, presents with a firm continuous border, and shows dermal necrobiosis on histology.
*   **Subacute cutaneous lupus erythematosus:** Often photodistributed, scaly, and positive for anti-Ro/SSA antibodies.
*   **[[Rheumatic Fever|Erythema marginatum]]:** Associated with [[acute rheumatic fever]]; lesions are transient, non-scaly, and migrate rapidly within hours.

### **Management and Treatment**
The primary goal is identifying and treating any underlying trigger (e.g., treating a superficial dermatophyte infection or screening for an occult malignancy). 

*   **First-line Therapies:**
    *   Topical [[Topical and Systemic Corticosteroids|corticosteroids]]: Applied to the advancing border to reduce local inflammation and pruritus.
    *   Oral antihistamines: Prescribed for symptomatic relief of itching.
*   **Alternative Topical Agents:**
    *   Topical calcineurin inhibitors, such as tacrolimus ointment, have been shown to be effective in clearing the annular erythema.
*   **Systemic Therapies (for refractory or widespread cases):**
    *   Systemic corticosteroids (though lesions frequently recur upon tapering).
    *   Empiric antibiotics or antifungals (if an occult infection is highly suspected but unproven).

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
