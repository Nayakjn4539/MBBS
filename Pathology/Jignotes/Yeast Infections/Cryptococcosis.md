---
status: pending
tags: []
subject: Pathology
topic: Yeast Infections
up: 297
---

# Cryptococcosis

### Etiology and Transmission
Cryptococcosis is an opportunistic fungal infection caused primarily by the encapsulated yeast *[[Cryptococcus neoformans]]*.
*   **Morphotype:** It exists exclusively as a [[yeast]] (5-10 Âµm in size) and reproduces by budding; it does not form hyphae or pseudohyphae.
*   **Transmission:** The infection is typically acquired through the inhalation of aerosolized spores associated with pigeon droppings found in soil and dust.

### Pathogenesis and Virulence Factors
The ability of *Cryptococcus neoformans* to evade host defenses and cause disseminated disease is driven by several unique virulence factors:

*   **Polysaccharide capsule:** Composed primarily of glucuronoxylomannan, this thick gelatinous capsule acts as a major virulence factor by inhibiting [[Phagocytosis|phagocytosis]] by alveolar macrophages, leukocyte migration, and recruitment of inflammatory cells. It also blocks dendritic cell maturation and downregulates the production of [[Interleukins|interleukin-12]] and interleukin-23. 
*   **Cell Size Variation:** The organism can evade destruction by forming massively enlarged Titan cells (>12 Âµm with thickened cell walls) or very small micro cells (2-4 Âµm) adapted for survival within [[macrophages]].
*   **[[Melanin]] Production:** The enzyme laccase catalyzes the formation of melanin within the yeast. Melanin provides antioxidant properties, decreases antibody-mediated phagocytosis, counteracts antifungal agents, binds iron, and maintains cell wall integrity.
*   **Enzymatic Degradation:** The fungus secretes [[phospholipases]] that degrade host cell wall components to aid tissue invasion, and urease which helps neutralize the reactive oxygen species and acidic pH inside the phagolysosome of the host cell.

### Organ Involvement and Clinical Manifestations
*   **Lungs (Primary Site):** The primary site of infection is the [[lung]], which is usually mild or asymptomatic in healthy individuals, but can present as a peripheral parenchymal granuloma.
*   **[[Central nervous system]] (CNS):** The major and most devastating lesions occur in the CNS, leading to [[cryptococcal meningitis]] or meningoencephalitis. It frequently affects the meninges, cortical gray matter, and basal nuclei.
*   **Disseminated Disease:** In severely immunosuppressed patients (such as those with [[acquired immunodeficiency syndrome]]), the fungus may disseminate widely to the skin, liver, [[spleen]], [[Adrenal Glands - Anatomy and Physiology|adrenal glands]], and bones.

### Morphological Features 

#### Gross Pathology
*   In the brain, the gelatinous masses of fungi expand the perivascular Virchow-Robin spaces within the gray matter and basal ganglia. 
*   This expansion produces highly characteristic, cystic-appearing structures known as **soap-bubble lesions**.

> [!warning] Diagram Alert
> Gross brain section showing multiple cystic "soap-bubble lesions" in the basal ganglia and cortical gray matter

#### Microscopic Pathology
The host tissue reaction is highly dependent on the immune status of the patient:
*   **In Immunosuppressed Patients:** The organisms evoke virtually no inflammatory reaction. Tissues show a "gelatinous reaction" characterized by large, gelatinous masses of encapsulated yeasts proliferating freely.
*   **In Immunocompetent Patients:** The fungi induce a chronic granulomatous reaction consisting of macrophages, [[lymphocytes]], and foreign body-type giant cells. Suppuration is rare.

### Laboratory Diagnosis
Diagnosis of cryptococcosis relies heavily on microscopic visualization and cerebrospinal fluid analysis. 

#### [[Cerebrospinal fluid]] (CSF) Findings
In cryptococcal meningitis, the Organization Of Nervous System typically shows:
*   Clear or slightly turbid appearance (may form a fibrin web on standing).
*   Raised opening pressure (>300 mm water).
*   Mononuclear pleocytosis consisting mostly of lymphocytes and some macrophages (100-1000 cells/Î¼l).
*   Elevated protein content and lowered glucose concentration.

#### Microscopic and Staining Characteristics

| Diagnostic Test / Stain | Findings & Utility |
| :--- | :--- |
| **India ink preparation** | Acts as a negative stain. The thick capsule repels the ink, appearing as a clear halo around the 5-10 Âµm budding yeast. Identifies the organism in 50% of meningitis cases. |
| **Mucicarmine stain** | Highly specific for *Cryptococcus*. Stains the capsular polysaccharide an intense red color. |
| **Periodic acid-Schiff (PAS)** | Stains the capsular polysaccharide an intense red color. |
| **Alcian blue** | Stains the mucopolysaccharides of the cryptococcal capsule. |
| **Gomori methenamine silver (GMS)** | Stains the fungal cell wall black, outlining the yeast forms. |
| **Antigen Detection** | Latex agglutination test using antibody-coated beads detects capsular polysaccharide antigen in CSF or serum; highly sensitive and specific. |

> [!warning] Diagram Alert
> Microscopic comparison showing India ink wet mount with a clear capsular halo around yeast cells, next to a Mucicarmine-stained tissue section showing bright red cryptococcal capsules

### Mnemonic for Cryptococcus
**C-R-Y-P-T-O**
**C** - **Capsule** (Thick polysaccharide capsule; main virulence factor)
**R** - **Respiratory transmission** (Inhalation of pigeon droppings)
**Y** - **Yeast** only (No hyphal forms)
**P** - **Phospholipases** and **Phenoloxidase** (Laccase for melanin production)
**T** - **Thick halo** seen on **India ink preparation**
**O** - **Opportunistic** CNS infection (**soap-bubble lesions**)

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
