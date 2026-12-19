---
status: pending
tags: []
  [
    PityriasisVersicolor,
    TineaVersicolor,
    MalasseziaFurfur,
    SkinDisorders,
    Dermatology,
    FungalInfections,
    KOHMount,
  ]
subject: Pediatrics
topic: Skin Disorders
up: 541
---

# pitryiasis versicolor

### Pityriasis Versicolor

**Pityriasis versicolor** (also known as [[Tinea versicolor]]) is a superficial fungal infection of the `skin that leads to altered `pigmentation and `scaling.

#### Etiology and Pathogenesis

- **Causative Organism:** The condition is caused by _[[Malassezia furfur]]_, which is a commensal yeast normally found on the `skin surface.
- Under certain conditions (like warm, humid environments or compromised immunity), this `commensal yeast` transforms into a pathogenic filamentous form, leading to the characteristic `skin lesions.

#### Clinical Features

- **Morphology:** The patient typically presents with scaly, perifollicular macules.
- **Pigmentation:** The lesions exhibit variable `pigmentation` and can appear as hypopigmented macules, erythematous macules, or hyperpigmented macules.
- **Scaling:** The lesions are covered with fine branny scales. A classic clinical sign is that these scales become much more prominent and accentuated upon gentle abrasion with a `glass slide.
- **Sites of Predilection:** The lesions are most frequently distributed over the `upper trunk (both anteriorly and posteriorly), the `neck, and occasionally extending to the proximal parts of the `upper extremities.

#### Diagnosis

- **Primary Investigation:** The gold standard bedside test is the [[KOH mount]] (Potassium Hydroxide preparation) of `skin scrapings.
- **Microscopic Findings:** The `KOH mount` typically reveals a mixture of short branched hyphae and [[spores]].
- **Pathognomonic Appearance:** This combination of `hyphae and `spores` is classically described as having a **"spaghetti and meatball appearance"**.

> [!warning] Diagram Alert
> Microscopic view of a KOH mount showing the classic "spaghetti and meatball appearance" consisting of short branched hyphae and cluster of spores

> **Mnemonic for Diagnosis:**
> Think of an **Italian Chef named Malassezia** who serves **Spaghetti (Hyphae)** and **Meatballs (Spores)** on your **Trunk**!

#### Treatment

The management depends on the severity and recurrence of the [[Hospital Infection Control|infection]].

- **Topical Therapy (First-line):**
  - Localized or standard cases respond well to [[Rosacea#Topical Therapy|topical therapy]] using [[imidazoles]].
  - **Drug of Choice:** 2% [[Ketoconazole]] (applied as a cream or shampoo).
  - **Duration:** Applying the `topical antifungal for 3 consecutive days is sufficient in most uncomplicated cases.
- **Systemic Therapy:**
  - Indicated for extensive disease or recurrent disease that fails to clear with `topical therapy`.
  - **Drugs of Choice:** Oral fluconazole or `oral itraconazole.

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
