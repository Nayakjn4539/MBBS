---
status: pending
tags: []
subject: Pathology
topic: Gram-Negative Bacterial Infections
up: 284
Date: 2026-07-19
Time: 08:51
video link:
---
# Chancroid

Robbins doesnt explicitly mention Chancroid, So these references are from official sources:
[[Microbiology/Jignotes/Uti/Chancroid|Chancroid]] - microbiology
[[Gynaecology/Jignotes/Sexually Transmitted Diseases/Chancroid|Chancroid]] - gynaecology
[[Dermatology/Jignotes/Sexually Transmitted Infections/Chancroid|Chancroid]] - Dermatology
[[Regimen for Chancroid Treatment]] - pharmacology treatement
### Chancroid: Overview and Etiology
Chancroid is a highly contagious, sexually transmitted infection (STI) characterized by painful genital ulcers and tender, suppurative lymphadenopathy (specifically inguinal buboes). 

*   **Causative Agent:** [[Haemophilus ducreyi]]
*   **Microbiology:** It is a fastidious, Gram-negative coccobacillus. On a Gram stain, the organisms classically align in parallel chains, often described as having a **"school of fish"** or **"railroad track"** appearance.
*   **Epidemiology:** It is highly endemic in resource-limited countries (parts of Africa, Asia, and the Caribbean) and is a well-documented cofactor for the transmission of the [[Human Immunodeficiency Virus]] (HIV).

### Pathogenesis
The development of chancroid involves the penetration of the mucosal barrier and evasion of the host immune response. 

1. **Entry:** H. ducreyi enters the skin or mucous membranes through microabrasions acquired during sexual intercourse.
2. **Attachment:** The bacteria adhere to extracellular matrix proteins and epithelial cells using specific adherence proteins. 
3. **Toxin Production:** The primary virulence factor is the cytolethal distending toxin (CDT). 
    *   CDT causes cell cycle arrest and [[apoptosis]] in host cells.
    *   This leads to the destruction of the epithelium (causing the ulcer) and the death of [[macrophages]] and [[T lymphocytes]], effectively crippling the local immune response.
4. **Tissue Destruction:** The organism also secretes hemolysins and resists phagocytosis, promoting localized [[Tissue Necrosis|necrosis]] and purulent [[inflammation]]. 

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of Haemophilus ducreyi, from mucosal microabrasion and cytolethal distending toxin release to epithelial apoptosis, ulcer formation, and lymphatic spread causing a bubo

### Clinical Features
After an [[Epidemiology of malaria. Add a note on Nation Programme on Malaria#Incubation Period|incubation period]] of 3 to 10 days, the disease progresses through characteristic stages:
*   **Initial Lesion:** Presents as a tender, erythematous papule on the external genitalia.
*   **Ulceration:** The papule rapidly evolves into a pustule and ruptures to form a classic **soft chancre**.
    *   **Characteristics of the Ulcer:** It is extremely painful, non-indurated (soft), with ragged, undermined margins. The base is covered with a yellowish-grey, purulent exudate. 
    *   Unlike [[syphilis]], lesions can be multiple due to autoinoculation ("kissing ulcers").
*   **Lymph Node Involvement:** Within 1 to 2 weeks, about 50% of patients develop painful, unilateral inguinal lymphadenopathy. These enlarged [[lymph nodes]] can undergo liquefactive necrosis to form a fluctuant bubo, which may spontaneously rupture and drain pus.

### Morphological Features (Gross and Microscopic)
**Gross Morphology:**
*   Sharply circumscribed, ragged ulcers with an erythematous halo and a friable, purulent base.
*   Fluctuant, enlarged inguinal lymph nodes with overlying skin erythema.

**Microscopic Morphology:**
The histological appearance of the ulcer bed is classically divided into three distinct vertical zones (the **Zones of Ricord**):
1. **Superficial Zone (Top):** Composed of necrotic exudate, [[Coagulation Cascade)|fibrin]], fragmented [[Leukocyte Classification#Neutrophils|neutrophils]], and clumped bacteria. 
2. **Middle Zone:** Exhibits marked neovascularization (newly formed [[blood vessels]]) with plump, swollen [[Mechanisms maintining Fluidity of Blood|endothelial cells]]. This granulation tissue is highly edematous and prone to bleeding.
3. **Deep Zone:** Characterized by a dense, chronic inflammatory infiltrate consisting predominantly of plasma cells and [[lymphocytes]]. 

### Laboratory Diagnosis
Because the clinical presentation can mimic other STIs, laboratory confirmation is essential.

*   **Direct Microscopy:** A smear from the ulcer edge or bubo aspirate subjected to Gram stain reveals Gram-negative coccobacilli in the classic **"school of fish"** pattern. 
*   **Culture:** H. ducreyi is highly fastidious. It requires specialized media, such as enriched chocolate agar with [[vancomycin]] (to inhibit normal flora), grown in a high-humidity, CO2-enriched environment. 
*   **Molecular Tests:** [[Molecular Diagnostics|Polymerase chain reaction]] (PCR) multiplex panels for genital ulcers are the gold standard due to their high sensitivity and ability to simultaneously test for [[Treponema pallidum]] and [[Herpes simplex virus]]. 

### Differential Diagnosis: Chancroid vs. Syphilis 
To distinguish between the two most famous "chancres", compare the findings below:

| Feature | Chancroid (Soft Chancre) | Syphilis (Hard Chancre) |
| :--- | :--- | :--- |
| **Causative Organism** | *Haemophilus ducreyi* | *Treponema pallidum* |
| **Pain** | **Exquisitely painful** | **Painless** |
| **Induration** | Soft, non-indurated | Firm, highly indurated (rubbery) |
| **Margins** | Ragged, irregular, undermined | Smooth, sharply demarcated, raised |
| **Ulcer Base** | Purulent, necrotic, grey-yellow | Clean, beefy red |
| **Lymphadenopathy** | Unilateral, painful, suppurative (bubo) | Bilateral, painless, non-suppurative |
| **Number of Lesions** | Often multiple (autoinoculation) | Usually solitary |

**Mnemonic to remember Chancroid vs. Syphilis pain:**
> *"You **DO CRY** with **H. ducreyi**"* 
> (Because the ulcer is soft and severely painful, making the patient cry, unlike the painless hard chancre of syphilis).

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
