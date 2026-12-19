---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 156
---

# Haemophilus Ducreyi

### Morphology
* Exhibits morphology as small **Gram-negative coccobacilli** measuring approximately 1-1.5 Âµm Ã— 0.6 Âµm.
* Exhibits strong pleomorphism and often takes up **bipolar staining**.
* Characteristic Arrangement: The bacilli have a tendency to occur in groups or parallel chains. This unique microscopic finding is classically described as a **"school of fish"** or **"railroad track"** appearance.

> [!warning] Diagram Alert
> Microscopic illustration of a Gram-stained smear demonstrating Gram-negative coccobacilli aligned in parallel chains, depicting the classic 'school of fish' appearance.

### Culture and Growth Requirements
Haemophilus ducreyi is a highly fastidious organism that does not grow on ordinary laboratory media and requires specific enriched conditions for primary isolation.
* **Growth Factors:** It requires **X factor** (hemin) for growth but does *not* require **V factor** (nicotinamide adenine dinucleotide or [[NAD]]).
* **Culture Media:** 
  * Grows successfully on rabbit-blood agar, fresh clotted rabbit blood, or chocolate agar.
  * Optimal isolation utilizes chocolate agar enriched with 1% **IsoVitalex**.
  * The addition of **[[Vancomycin]]** is used to make the medium selective by inhibiting normal Gram-positive flora.
* **Incubation Conditions:** Requires incubation at 33Â°C to 35Â°C in a highly humid atmosphere supplemented with 5-10% carbon dioxide ($CO_2$) for 2 to 8 days.
* **Colony Characteristics:** Forms small (1-2 mm), grey, translucent, and non-mucoid colonies.

### Biochemical Reactions
* Unlike other members of the *Haemophilus* genus, *H. ducreyi* is biochemically inert.
* Presumptive identification relies heavily on its requirement for X factor exclusively, which can be demonstrated by observing growth only around an X disk on factor-deficient agar.

| Pathogen | X factor Requirement | V factor Requirement |
| :--- | :--- | :--- |
| **[[Haemophilus influenzae]]** | Positive | Positive |
| **Haemophilus ducreyi** | Positive | Negative |
| **Haemophilus parainfluenzae** | Negative | Positive |

### Pathogenesis and Clinical Features
*H. ducreyi* is the etiologic agent of **[[Chancroid]]** (also known as **soft chancre**), which is a highly contagious sexually transmitted disease (STD).
* **Incubation Period:** Ranges from 4 to 7 days.
* **Ulcer Presentation:** Characterized by a **painful genital ulcer** that bleeds easily upon contact. The edges of the ulcer are ragged, soft, and non-indurated, with no inflammation of the surrounding skin.
* **Lymph Node Involvement:** Infection frequently leads to the development of enlarged, severely tender **inguinal lymph nodes**, clinically referred to as **buboes**. These buboes may undergo suppuration and rupture, draining purulent exudate.
* **Immunity:** No lasting immunity is generated following the infection, though the patient may develop localized hypersensitivity.

> **Mnemonic for Chancroid vs. Syphilis:**
> **"You *do cry* with *H. ducreyi*!"**
> This helps you remember that the ulcer caused by *H. ducreyi* (Chancroid) is exquisitely **painful**, contrasting sharply with the **painless** hard chancre of [[Syphilis]].

### Differential Diagnosis of Genital Ulcerative Diseases
Accurate diagnosis is critical as several sexually transmitted pathogens cause genital ulcers and lymphadenopathy, but with distinctly different pain profiles.

| Etiology | Disease | Genital Ulcer Characteristics | [[Lymph Node]] Characteristics |
| :--- | :--- | :--- | :--- |
| **Haemophilus ducreyi** | Chancroid | **Painful** ulcer | **Painful** buboes |
| **[[Treponema pallidum]]** | Syphilis (Primary) | **Painless** ulcer (hard chancre) | **Painless** buboes |
| **[[Chlamydia trachomatis]]** (L1-L3) | [[Lymphogranuloma venereum]] | **Painless** ulcer | **Painful** buboes |
| **[[Granuloma Inguinale\|Klebsiella granulomatis]]** | [[Donovanosis]] | **Painless** ulcer (beefy red) | Pseudo buboes |

### Laboratory Diagnosis
* **Specimen Collection:**
  * Carefully wipe the lesion with a dry swab to remove debris.
  * Roll a sterile swab firmly over the base and margins of the ulcer.
  * Alternatively, crush a piece of granulation tissue between two slides, or aspirate pus from an intact bubo.
* **Direct Microscopy:** A rapid Giemsa stain, Wright's stain, or Gram stain will reveal the characteristic "school of fish" arrangement of Gram-negative coccobacilli.
* **Culture:** Inoculation onto selective chocolate agar with IsoVitalex and Vancomycin.
* **Agglutination Test:** Because *H. ducreyi* is antigenically homogeneous, isolates from cultures can be rapidly confirmed via a slide agglutination test utilizing specific antiserum.
* **Molecular Diagnostics:** A multiplex PCR assay has been developed and is highly effective for the simultaneous detection and differentiation of common agents of genital ulcers (*H. ducreyi*, *Treponema pallidum*, and *Herpes simplex virus*).

### Treatment
* **Drug of Choice:** Macrolides (such as oral **[[Azithromycin]]** or **[[Erythromycin]]**) or third-generation cephalosporins (such as intramuscular **[[Antibacterials that Inhibit Cell Wall Synthesis|Ceftriaxone]]**) are highly effective.
* **Alternative Therapies:** [[Cotrimoxazole]] (trimethoprim-sulfamethoxazole) or [[Ciprofloxacin]] can be used, though antimicrobial resistance patterns should be monitored.
* Due to the sexually transmitted nature of the disease, all recent sexual partners must also be evaluated and treated concurrently to prevent reinfection and limit transmission.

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
