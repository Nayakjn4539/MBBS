---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 784
---

# Lower Female Genital Tract - Chlamydia Trachomatis

# [[Chlamydia trachomatis]] Infection of the Lower Female Genital Tract

### Organism Characteristics
Chlamydia trachomatis is a small, Gram-negative bacterium that acts as an obligate intracellular pathogen. It is highly adapted to the intracellular environment of the host, utilizing host [[amino acids]] and [[Adenosine Triphosphate|ATP]] for energy, as it is unable to synthesize its own ATP. It is the most common cause of bacterial sexually transmitted infections worldwide.

### Unique Life Cycle
The organism exhibits a unique biphasic life cycle alternating between two distinct morphological forms. 

> [!warning] Diagram Alert
> life cycle of Chlamydia trachomatis showing the extracellular elementary body entering the host cell, preventing lysosomal fusion, differentiating into the reticulate body for replication, and exiting as new elementary bodies

*   **Elementary Body (EB):** The metabolically inactive, spore-like infectious form. EBs use a type III secretion system to inject a protein called TARP into host cells, triggering actin remodeling and uptake via [[receptor-mediated endocytosis]].
*   **Reticulate Body (RB):** The metabolically active, replicating form. Once inside the host endosome, the bacteria modify the compartment by recruiting host lipids and GTPases, preventing fusion with the lysosome. The EB then differentiates into the RB, which utilizes host ATP to replicate before reorganizing back into EBs to lyse or extrude from the cell.

| Feature | Elementary Body (EB) | Reticulate Body (RB) |
| :--- | :--- | :--- |
| **Metabolic State** | Inactive | Active |
| **Infectivity** | Infectious | Non-infectious |
| **Location** | Extracellular (survives outside host) | Intracellular (within modified endosome) |
| **Primary Function** | Entry into the host cell | Replication and growth |

> **Mnemonic:** 
> **E**lementary body **E**nters the cell (Endocytosis).
> **R**eticulate body **R**eplicates (uses host Resources).

### Classification by Serotypes
Different serotypes of Chlamydia trachomatis target different tissues and cause distinct clinical syndromes. 

| Serotype | Associated Disease |
| :--- | :--- |
| **D to K** | Urogenital infections (e.g., cervicitis, nongonococcal urethritis), [[Chlamydial Conjunctivitis#Inclusion Conjunctivitis\|inclusion conjunctivitis]] |
| **L1, L2, L3** | [[Lymphogranuloma venereum]] (LGV) |
| **A, B, C** | [[Trachoma]] (severe ocular infection primarily in children) |

> **Mnemonic for Serotypes:**
> **A, B, C:** **A** **B**lind **C**hild (Trachoma).
> **D to K:** **D**own there (Genital tract infections).
> **L1-L3:** **L**ymph nodes (Lymphogranuloma venereum).

### Clinical Manifestations in the Female Genital Tract
Infections by serotypes D-K are frequently asymptomatic in women, meaning they often go unnoticed and untreated, leading to severe long-term sequelae. 

*   **Cervicitis:** The primary site of infection in the lower female genital tract. Manifests with a mucopurulent discharge dominated by [[Leukocyte Classification#Neutrophils|neutrophils]].
*   **[[Urethritis]]:** Causes dysuria and frequency, often termed nongonococcal urethritis.
*   **Ascending Infection Complications:**
    *   **[[Pelvic inflammatory disease]] (PID):** Spread of the infection to the [[uterus]], [[fallopian tubes]], and [[ovaries]].
    *   **[[Ectopic pregnancy]] and Infertility:** Resulting from chronic inflammation and scarring of the fallopian tubes.
    *   **Perihepatic inflammation:** Also known as [[Fitz-Hugh-Curtis syndrome]].
*   **Co-infections:** Chlamydial infection can act as a significant cofactor for the spread and acquisition of the [[human immunodeficiency virus]] (HIV).

### Lymphogranuloma Venereum (LGV)
Caused by serotypes L1, L2, and L3, LGV is a distinct, more invasive sexually transmitted disease with pronounced lymphatic involvement.

*   **Primary Lesion:** Often an unnoticed, painless genital ulcer.
*   **Regional Lymphadenopathy:** Occurs typically within 30 days of infection. The [[lymph nodes]] become markedly enlarged and tender.
*   **Late Complications:** If untreated, chronic inflammation leads to extensive [[fibrosis]], causing local lymphatic obstruction, [[lymphedema]], and debilitating strictures in the anogenital tract.

### Pathology and Morphology
*   **Gram Stain:** Chlamydia trachomatis organisms are **not** visible on routine Gram-stained smears or standard tissue sections. 
*   **Urogenital Infection (D-K):** The mucosa shows non-specific acute and chronic inflammation with a marked neutrophilic exudate. Chlamydial inclusions may occasionally be seen in the cytoplasm of epithelial cells.
*   **Lymphogranuloma Venereum (L1-L3):**
    *   *Microscopically:* Affected lymph nodes exhibit a mixed granulomatous and neutrophilic inflammatory response.
    *   *Classic Feature:* Development of stellate abscesses—irregularly shaped, star-like foci of [[Tissue Necrosis|necrosis]] heavily infiltrated by neutrophils, surrounded by palisading macrophages and granulomas.

> [!warning] Diagram Alert
> histological appearance of a lymph node in lymphogranuloma venereum showing central stellate abscesses surrounded by granulomatous inflammation

### Laboratory Diagnosis
Historically, culture was used but has been largely replaced due to its time-consuming nature and need for specialized facilities.

*   **Nucleic Acid Amplification Tests (NAATs):** Currently the gold standard. Highly sensitive and specific PCR tests performed on genital swabs or urine specimens.
*   **Biopsy and [[Thyroid Gland - Goitre#Cytology|Cytology]]:** In active LGV lesions, chlamydial inclusions can occasionally be demonstrated in smears of exudate or tissue sections.
*   **Serology:** Useful primarily in chronic cases of LGV to demonstrate specific antibodies to the L1-L3 serotypes.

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
