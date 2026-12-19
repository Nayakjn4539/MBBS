---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1062
---

# Griseofulvins

### Griseofulvin

Griseofulvin is a narrow-spectrum, fungistatic antibiotic utilized specifically for the systemic treatment of superficial mycotic infections caused by dermatophytes.

#### Mechanism of Action
*   **Inhibition of Mitosis:** Griseofulvin interferes with fungal cell division (mitosis) by binding to polymerized [[microtubules]] and disrupting their function.
*   **Cellular Effect:** As a result of this interference, daughter nuclei fail to move apart, producing multinucleated and stunted fungal hyphae rather than causing a direct metaphase arrest. 
*   **Target Deposition:** It is highly **keratophilic**. The drug is deposited in the [[Keratinocytes|keratin]] precursor cells of the skin, [[hair]], and [[Nail#Nails|nails]]. As these cells differentiate and grow, the drug binds tightly to the keratin, making the newly formed tissue highly resistant to fungal invasion. 

> [!warning] Diagram Alert
> mechanism of action of griseofulvin showing its binding to polymerized microtubules within a fungal cell, disrupting the mitotic spindle and leading to stunted, multinucleated fungal hyphae

#### Antimicrobial Spectrum
*   **Highly Active Against:** Dermatophyte species including *[[Microsporum]]*, *[[Epidermophyton]]*, and *[[Trichophyton]]*.
*   **Ineffective Against:** It has strictly no effect on bacteria, *[[Candida Albicans|Candida]]* species, or fungi that cause deep systemic mycoses.

#### Pharmacokinetics (ADME)
| Parameter | Description |
| :--- | :--- |
| **Absorption** | Oral absorption is incomplete due to extremely low water solubility. **Clinical pearl:** Absorption is significantly enhanced by taking the drug with a **fatty meal** and by using ultramicrosize (microfined) drug formulations. |
| **Distribution** | Concentrates heavily in keratin-forming cells. Only a tiny fraction is present in body fluids and other tissues. It reaches the stratum corneum within 4 to 8 hours of oral administration, aided by sweat and transepidermal fluid loss. |
| **Metabolism** | Extensively metabolized in the liver, primarily by methylation. It is a potent inducer of hepatic [[cytochrome P450]] enzymes. |
| **Excretion** | Metabolites are primarily excreted in the urine. |
| **Half-life** | Plasma half-life is approximately 24 hours, but it persists for weeks in the skin and keratin. |

#### Therapeutic Uses
Since it targets growing keratin, treatment must be continued until the infected tissue is completely replaced by normal, healthy tissue. 

*   **[[Tinea capitis]] (Scalp Ringworm):** Remains the drug of choice in children due to its well-established efficacy, safety profile, and availability as an oral suspension.
*   **[[Tinea cruris]], [[Tinea corporis]], and [[Tinea pedis]]:** Effective for ringworm of the glabrous skin. Though topical therapy is often sufficient for tinea pedis, severe or hyperkeratotic cases (often due to *Trichophyton rubrum*) may require higher-than-conventional doses of oral Griseofulvin.
*   **[[Onychomycosis]] (Nail infections):** Can be used, but generally superseded by [[terbinafine]] or [[itraconazole]], which are far more effective. 

**Duration of Therapy Timeline**
| Infection Site | Required Treatment Duration |
| :--- | :--- |
| Scalp and Hair | Approximately 1 month |
| Fingernails | 6 to 9 months |
| Toenails | At least 1 year |

#### Adverse Effects
Toxicity is generally low and reversible. 
*   **Neurological:** Headache is the most common complaint (seen in up to 15% of patients). Peripheral neuritis and other CNS symptoms occur occasionally.
*   **Gastrointestinal:** Nausea, vomiting, and general GI disturbances.
*   **Dermatological/Hypersensitivity:** Photosensitivity (photoallergy), cold and warm urticaria, lichen planus, erythema multiforme-like rashes, and vesicular eruptions.
*   **Hepatic:** Hepatotoxicity / hepatitis may occur and warrants immediate discontinuation.
*   **Hematological:** [[Leukopenia]], [[neutropenia]], punctate basophilia, and monocytosis can develop but often resolve even with continued therapy. Weekly blood studies are advised during the first month of treatment.
*   **Other:** Augmentation of the effects of alcohol, transient estrogen-like effects in children, and a moderate increase in fecal protoporphyrins.

#### Drug Interactions
As a potent enzyme inducer, Griseofulvin upregulates hepatic cytochrome P450 enzymes, leading to clinically significant interactions:
1.  **Warfarin:** Rate of metabolism is increased, decreasing anticoagulant efficacy. Warfarin doses typically need upward adjustment.
2.  **Oral contraceptive agents:** Efficacy of low-estrogen pills is reduced, which can lead to contraceptive failure.
3.  **Alcohol:** Effects of alcohol are augmented when consumed concurrently.

> **Mnemonic for Griseofulvin attributes: "FAT GRISE"**
> *   **F**atty meals increase absorption
> *   **A**lcohol intolerance / Augmentation
> *   **T**inea capitis (Drug of choice in kids)
> *   **G**I upset & **G**rowing keratin targeting
> *   **R**ashes & **R**enal issues (albuminuria)
> *   **I**nducer of CYP450 (Watch out for Warfarin/OCPs!)
> *   **S**unlight sensitivity (Photoallergy)
> *   **E**strogen-like effects in children

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
