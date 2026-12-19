---
status: pending
tags: []
subject: Dermatology
topic: Bacterial Infections
up: 53
---


# Staphylococcal Scalded Skin Syndrome (SSSS)

### Overview and Etiology
Staphylococcal Scalded Skin Syndrome (SSSS) is an acute, potentially life-threatening bacterial skin infection that presents with widespread, burn-like peeling of the skin. 
*   **Causative Organism:** *[[Staphylococcus aureus]]*. Specifically, it is most often associated with phage group 2, types 71 or 55.
*   **Target Population:** It primarily affects infants in the first few weeks of life and young children, although it can occasionally occur in older children.

### Pathogenesis
*   **Distant Focus of Infection:** The infection does not primarily originate in the peeling skin itself; rather, *Staphylococcus aureus* colonizes a distant focal infection site such as the pharynx, nose, ear, conjunctiva, or a localized infected wound or furuncle. 
*   **Toxin Production:** The bacteria release exfoliative toxins (specifically toxins A, B, and D) into the bloodstream, which disseminate systemically.
*   **Mechanism of Blistering:** The exfoliative toxins act as highly specific proteases that target and cleave desmoglein 1, an important desmosomal adhesion molecule in the upper epidermis. This is the exact same antigenic target affected by autoantibodies in [[pemphigus foliaceus]].
*   **Histological Result:** The cleavage of desmoglein 1 causes an intraepidermal split below the [[granular layer]] of the [[epidermis]], resulting in superficial acantholysis without full-thickness necrosis.

> [!warning] Diagram Alert
> Illustration comparing the subcorneal intraepidermal split seen in SSSS versus the full-thickness epidermal necrosis seen in Toxic Epidermal Necrolysis

### Clinical Features
*   **Onset and Systemic Symptoms:** The disease begins abruptly with [[fever]], malaise, and profound skin tenderness.
*   **Cutaneous Eruption:** 
    *   A rapid onset of periorificial erythema and crusting.
    *   Erythema classically begins in the neck, groins, and axillae.
    *   This rapidly progresses to widespread, sheet-like epidermal peeling and the formation of flaccid bullae.
*   **Classic Signs:**
    *   **Positive [[Pemphigus Vulgaris|Nikolsky's sign]]:** A true Nikolsky's sign is present, where applying lateral, tangential pressure to unblistered skin causes the epithelium to shear off.
*   **Sparing:** There is characteristic sparing of the palms, soles, and mucous membranes. Oral lesions are absent because the oral mucosa has a low concentration of desmoglein 1.

### Investigations and Diagnosis
*   **Histopathology / Frozen Section:** Examination of the blister roof reveals cleavage below the granular layer with no full-thickness keratinocyte necrosis.
*   **Cultures:** Because the generalized rash is toxin-mediated, cultures from the bullae or peeling skin are typically sterile. Cultures should instead be taken from the suspected primary infectious focus (e.g., mucous membranes of the ear, nose, or throat).

### Differential Diagnosis: SSSS vs. TEN
It is critical to distinguish SSSS from [[Toxic Epidermal Necrolysis]] (TEN), as their treatments differ significantly. 

| Feature | Staphylococcal Scalded Skin Syndrome | Toxic Epidermal Necrolysis |
| :--- | :--- | :--- |
| **Etiology** | *Staphylococcus aureus* infection at a distant focus | Severe adverse drug reaction |
| **Typical Age Group** | Infants and young children | Can occur at any age, commonly adults |
| **Level of Epidermal Split** | Subcorneal / below the granular layer | Full-thickness keratinocyte necrosis |
| **Mucosal Involvement** | Absent (normal mucosa) | Severe (e.g., hemorrhagic crusts) |
| **Nikolsky's Sign** | True Nikolsky's sign (due to acantholysis) | Pseudo-Nikolsky's sign (due to tissue necrosis) |

### Treatment and Management
Patients with SSSS can become severely ill and carry a mortality rate of 2-3%, necessitating prompt intervention.
1.  **Antimicrobial Therapy:** First-line treatment involves penicillinase-resistant penicillins. Options include intravenous oxacillin or nafcillin. Other alternatives include IV cefazolin, and in cases where methicillin-resistant Staphylococcus aureus (MRSA) is suspected, IV [[vancomycin]].
2.  **Supportive Care:** Aggressive supportive measures are essential, similar to the management of burn patients. This includes fluid therapy, correction of electrolyte imbalances, and temperature regulation.

> **Mnemonic for SSSS:**
> **S** – *Staphylococcus aureus* (Phage type II)
> **S** – **S**uperficial split (Below granular layer via desmoglein 1 cleavage)
> **S** – **S**paring of mucous membranes, soles, and palms
> **S** – **S**eparation of skin (True Nikolsky's sign is positive)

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
