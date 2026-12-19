---
status: pending
tags: []
subject: Microbiology
topic: Bacteriology
up: 125
---

# Moraxella Catarrhalis

#### Taxonomy and Historical Background
*   **Former Names:** Previously classified as *Neisseria catarrhalis* and later as *Branhamella catarrhalis* before being assigned to the genus *Moraxella*.
*   **Habitat:** It is a harmless commensal that forms part of the [[normal microbial flora]] of the [[upper respiratory tract]] and the genital tract.

#### Morphology
*   **Gram Stain:** Appears as Gram-negative diplococci.
*   **Shape and Arrangement:** The cells are oval-shaped (0.6–1 µm in size) and characteristically arranged in pairs with their adjacent sides flattened, closely resembling *Neisseria* species.
*   **Motility:** Non-motile.

> [!warning] Diagram Alert
> Microscopic view showing Gram-negative diplococci with adjacent flattened sides, surrounded by polymorphonuclear leukocytes (pus cells)

#### Cultural Characteristics
*   Unlike the fastidious pathogenic *Neisseria* species, *Moraxella catarrhalis* is less demanding and can grow easily on ordinary basal media, such as nutrient agar.
*   It is an obligate aerobe.

#### Biochemical Reactions
*   **[[Biochemical Tests for bacterial Identification#Catalase Test|Catalase test]]:** Positive.
*   **[[Biochemical Tests for bacterial Identification#Oxidase Test|Oxidase test]]:** Positive.
*   **Sugar Fermentation:** It is **asaccharolytic**, meaning it does *not* ferment any carbohydrates (differentiating it from *[[Neisseria meningitidis]]* and *[[Neisseria gonorrhoeae]]*).
*   **Tributyrin hydrolysis test:** Positive. The organism uniquely hydrolyzes tributyrin, which is a key diagnostic test for its identification.

#### Pathogenesis and Clinical Syndromes
Although primarily a commensal, *Moraxella catarrhalis* acts as an opportunistic pathogen when host immunity is compromised or anatomical barriers are breached.
*   **Lower respiratory tract infections:** It is a notorious cause of opportunistic infections like bronchitis and [[pneumonia]], particularly in adults with chronic obstructive airway disease ([[Chronic Bronchitis|COPD]]).
*   **[[Otitis media]]:** It is one of the leading bacterial causes of [[acute otitis media]] in children (alongside *Streptococcus pneumoniae* and *[[Haemophilus influenzae]]*).
*   **Sinusitis:** A common etiology for acute and chronic sinusitis.
*   **Rare Infections:** Less commonly, it has been isolated in cases of meningitis, [[Infective Endocarditis|endocarditis]], and [[septic arthritis]].

#### Treatment and Resistance
*   **Beta-lactamase production:** A significant majority of *Moraxella catarrhalis* strains produce beta-lactamases, rendering them intrinsically resistant to penicillin and [[ampicillin]].
*   **Antimicrobial Therapy:** Infections are typically treated with beta-lactamase inhibitor combinations (e.g., amoxicillin-clavulanate), second or third-generation cephalosporins, or macrolides.

---

### Mnemonic for *Moraxella catarrhalis*
**M. CAT**
*   **M** - **M**iddle ear infections (Otitis media)
*   **C** - **C**OPD exacerbations / **C**atalase positive
*   **A** - **A**saccharolytic (does not ferment sugars)
*   **T** - **T**ributyrin hydrolysis positive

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
