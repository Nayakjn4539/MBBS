---
status: pending
tags: []
subject: Dermatology
topic: Granulomatous Disorders
up: 299
---
# Granuloma Annulare

### Definition and Overview
Granuloma annulare (GA) is a benign, self-limited, non-infectious granulomatous skin disease. It classically presents as skin-colored to erythematous dermal papules that coalesce to form an annular pattern. While the exact etiology is unknown, it represents a delayed hypersensitivity reaction with focal degeneration of dermal collagen (necrobiosis).

> [!warning] Diagram Alert
> Clinical photograph showing erythematous dermal papules arranged in an annular pattern on the dorsal aspect of the hand

### Etiology and Associated Conditions
The exact trigger for Granuloma annulare is often elusive, but several precipitating factors and systemic associations have been identified in the literature:
*   **Systemic Associations:**
    *   [[Diabetes mellitus]] (Historically linked, though the association remains controversial)
    *   [[Hyperlipidemia|Dyslipidemia]]
    *   [[Hashimoto Thyroiditis|Autoimmune thyroiditis]]
    *   [[HIV  AIDS|HIV infection]]
    *   Malignancy (Especially [[myelodysplastic syndrome]], B-cell chronic lymphocytic leukemia, and solid tumors; primarily associated with the atypical or generalized variant)
*   **Precipitating Factors:**
    *   Trauma, insect stings (e.g., bee sting), and waxing
    *   Vaccinations (e.g., BCG vaccination, tetanus toxoid vaccination)
    *   Infections (e.g., Borrelia infection, [[HSV Infection|Herpes zoster]] leading to a Wolf isotopic response)

**Mnemonic for GA Associations:**
Remember **"GA Has Many Triggers"**
*   **G**lucose issues (Diabetes mellitus)
*   **A**utoimmune ([[Thyroiditis]])
*   **H**IV
*   **M**alignancy (Myelodysplastic syndrome, [[Lymphoma]])
*   **T**riglycerides (Dyslipidemia)

### Clinical Variants
Granuloma annulare exhibits a diverse clinical spectrum. The variants are classified based on morphology, distribution, and depth of the lesions.

| Variant | Clinical Features | Common Locations |
| :--- | :--- | :--- |
| **Localized GA** | Most common type. Firm dermal papules coalescing into an annular plaque with central clearing. Asymptomatic. | Pressure points, dorsal aspect of hands, knuckles, feet, ankles. |
| **Generalized (Disseminated) GA** | Widespread papules or annular plaques (usually >10 lesions). More recalcitrant. Often linked to systemic disease. | Trunk, neck, extremities. |
| **Subcutaneous (Nodular) GA** | Deep, firm, asymptomatic subcutaneous nodules. Often seen in children (can be congenital). | Lower legs, scalp, occasionally penis. |
| **Perforating GA** | Papules with central umbilication and crusting. Result of transepidermal elimination of degenerated collagen. | Extensor surfaces of extremities. |
| **Patch-type GA** | Macular erythematous patches, often poorly demarcated. | Trunk and limbs. |

### Histopathology
A skin biopsy is confirmatory and shows a classic pattern of [[granulomatous inflammation]]:
*   **Palisaded granuloma** or **interstitial granuloma** in the mid-to-upper dermis.
*   Central zone of **altered collagen** (often termed **necrobiosis**).
*   Surrounding infiltrate consisting of histiocytes, [[lymphocytes]], and occasional multinucleated giant cells.
*   Presence of **dermal mucin** (highlighted by Alcian blue or colloidal iron stains) within the center of the granuloma is a distinguishing feature separating GA from other granulomatous diseases like [[Necrobiosis lipoidica]]. 

> [!warning] Diagram Alert
> Histopathology slide showing a palisaded granulomatous dermatitis with central necrobiotic collagen and increased dermal mucin

### Diagnosis and Differential Diagnosis
Diagnosis is predominantly clinical for the localized variant but may require a punch biopsy in atypical or generalized cases.

*Differential Diagnosis to consider:*
*   [[Tinea corporis]] (Lacks the surface scale of tinea; negative KOH prep).
*   Necrobiosis lipoidica (Typically on anterior shins, features prominent yellow-brown color, epidermal atrophy, and telangiectasias; lacks dermal mucin histologically).
*   Granuloma multiforme.
*   [[Sarcoidosis]] (Usually lacks necrobiosis and mucin; "naked granulomas").
*   [[Erythema annulare centrifugum]].
*   [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis|Rheumatoid nodules]] (Clinically similar to subcutaneous GA).

### Management
Because Granuloma annulare is benign and often self-resolving (especially the localized form), observation is a reasonable first-line approach. Up to 50% of localized lesions resolve spontaneously within 2 years. Interestingly, lesions occasionally resolve following the trauma of a diagnostic biopsy.

#### Localized Disease
*   **Topical Therapies:** Corticosteroids (often under occlusion), topical calcineurin inhibitors (e.g., pimecrolimus), and imiquimod cream.
*   **Procedural:** Intralesional corticosteroids (e.g., triamcinolone acetonide), cryotherapy, or pulsed dye laser (595-nm).

#### Generalized / Recalcitrant Disease
Treatment for disseminated GA is challenging and often requires systemic agents or light therapy:
*   **Phototherapy:** Narrowband UVB, [[Psoriasis|PUVA therapy]] (systemic or bath), UVA1 phototherapy, or excimer laser.
*   **Systemic Anti-inflammatory / Immunomodulators:**
    *   Antimalarials (e.g., hydroxychloroquine, [[chloroquine]]).
    *   Isotretinoin (e.g., isotretinoin, etretinate, acitretin).
    *   [[Dapsone]].
    *   Niacinamide (high-dose).
    *   Fumaric acid esters.
    *   [[Cyclosporine]].
*   **Antibiotics:** Combination therapies such as monthly [[rifampin]], [[ofloxacin]], and [[minocycline]] (ROM therapy), or [[doxycycline]] alone.
*   **Biologics (TNF-alpha inhibitors):** Targeted therapies like [[adalimumab]], [[infliximab]], or [[etanercept]] have shown significant efficacy in refractory cases.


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
