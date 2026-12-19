---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 781
---

# Lower Female Genital Tract - Trichomonas Vaginalis

### [[Trichomonas Vaginalis]] in the Lower Female Genital Tract

#### Overview and Pathogenesis
*   **Etiology:** Trichomonas vaginalis is a pathogenic protozoan that commonly infects the lower female genital tract. 
*   **Prevalence:** It is a highly prevalent parasitic agent, estimated to be harboured by up to 25% of adult women in their lower genital tract.
*   **Predisposing Factors:** While infections can occur in any sexually active woman, they are noted to be particularly common among pregnant women and diabetic women.
*   **Clinical Lesions:** The organism is a frequent cause of vaginitis and [[Vulvovahinitis#Vulvovaginitis|vulvovaginitis]]. It is also one of the classic infectious agents implicated in the development of [[chronic cervicitis]], disrupting the normal mixed vaginal flora.

#### Cytological and Pap Smear Findings
The diagnosis of [[trichomoniasis]] can frequently be established during routine exfoliative cytology evaluation using a Pap smear. 

*   **Background Changes:** Smears from infected women may sometimes show no distinct cytomorphological changes, but more commonly, they exhibit non-specific acute inflammatory changes.
*   **Organism Morphology:** On microscopic examination, the parasite typically appears in the background of the smear as a fuzzy, grey-green, round or elliptical structure.
*   **Size:** The protozoan generally measures between 8 and 20 Î¼m in diameter.
*   **Nuclear Features:** A defining cytological characteristic is the presence of a small, vesicular [[nucleus]] within the organism.

> [!warning] Diagram Alert
> microscopic appearance of trichomonas vaginalis in a pap smear showing fuzzy grey-green elliptical structures with small vesicular nuclei against an inflammatory background

#### Mnemonic for Trichomonas Vaginalis Morphology & Features
To easily recall the exam-relevant features, remember the acronym **TRICH**:
*   **T** - **T**wenty-five percent of adult women can harbour this parasitic agent.
*   **R** - **R**ound or elliptical structure.
*   **I** - **I**nflammatory changes (acute and non-specific) commonly seen in the smear background.
*   **C** - **C**ervicitis, vaginitis, and vulvovaginitis are the primary clinical presentations.
*   **H** - **H**azy/fuzzy, grey-green appearance with a tiny vesicular nucleus.

#### Summary of Key Characteristics

| Feature | Description |
| :--- | :--- |
| **Organism Classification** | Protozoan / Parasitic agent |
| **Target Tissues** | [[Vulva]], [[vagina]], and uterine cervix |
| **High-Risk Groups** | Pregnant women, diabetic women |
| **Smear Background** | Normal or acute inflammatory exudate |
| **Size & Shape** | 8-20 Î¼m; Round or elliptical |
| **Staining Appearance** | Fuzzy, grey-green structure |
| **Cellular Detail** | Small, vesicular nucleus |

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
