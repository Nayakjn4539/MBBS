---
status: pending
tags: []
subject: Pathology
topic: Gram-Positive Bacterial Infections
up: 274
---

# Streptococcal infections

### General Characteristics
> [!warning] Diagram Alert
> Illustration showing the division of Gram-positive cocci in a single plane, forming pairs or chains characteristic of Streptococci

*   Streptococci are gram-positive cocci that characteristically grow in pairs or chains, resulting from division in a single plane.
*   They cause a wide range of suppurative infections (affecting the skin, [[oropharynx]], [[Anantomical development of lungs|lungs]], and heart valves) as well as postinfectious syndromes.
*   **Classification**:
    *   **Haemolytic properties**: Divided into $\alpha$-hemolytic (partial green haemolysis), $\beta$-hemolytic (complete clear haemolysis), and nonhemolytic ($\gamma$).
    *   **Lancefield antigens**: $\beta$-hemolytic streptococci are further subclassified based on antigenic differences in group-specific polysaccharides located in the bacterial cell wall (designated by letters A, B, C, etc.).

### Major Pathogenic Species and Associated Diseases

#### 1. Group A Streptococcus (GAS) - *Streptococcus pyogenes*
*   **Habitat**: Commonly colonizes the throat and skin.
*   **Associated Diseases**:
    *   **Non-invasive**: Pharyngitis (strep throat), [[impetigo]].
    *   **Invasive/Severe**: [[Erysipelas]], [[necrotizing fasciitis]] (often referred to as "flesh-eating bacteria"), and [[toxic shock syndrome]] (TSS).
    *   **Toxin-mediated**: [[Streptococcal infections|Scarlet fever]].
    *   **Post-infectious (Immune-mediated)**: [[Rheumatic fever]] and poststreptococcal glomerulonephritis.

#### 2. Group B Streptococcus (GBS) - *Streptococcus agalactiae*
*   **Habitat**: Colonizes the female genital tract.
*   **Associated Diseases**: Major cause of [[neonatal sepsis]] and neonatal meningitis. Also causes chorioamnionitis in pregnancy.

#### 3. *Streptococcus pneumoniae* ($\alpha$-hemolytic)
*   **Habitat**: Often colonizes the oropharynx.
*   **Associated Diseases**: The most important cause of community-acquired pneumonia (typically with lobar distribution) in older adults, and bacterial meningitis in children and adults.

#### 4. Viridans-group Streptococci
*   **Habitat**: Form part of the normal oral microbiota. Includes both $\alpha$-hemolytic and nonhemolytic strains.
*   **Associated Diseases**: Common cause of [[infective endocarditis]]. A specific member, *Streptococcus mutans*, is the major cause of dental caries.

#### 5. *Enterococci* (Closely Related)
*   Gram-positive cocci that also grow in pairs and chains, making them difficult to distinguish from streptococci by morphology alone.
*   Often resistant to commonly used antibiotics; significant cause of endocarditis and urinary tract infection.

---

### Pathogenesis and Virulence Factors
> [!warning] Diagram Alert
> Flowchart detailing the virulence mechanisms of S. pyogenes including the antiphagocytic capsule, M protein, and secreted toxins

Different species elaborate distinct [[Bacillus Anthracis#Virulence Factors|virulence factors]] and [[Mechanisms of Bacterial Injury#Exotoxins|exotoxins]] to evade the host immune system and damage tissues:

**1. Evasion of Phagocytosis**:
*   **Capsule**: *S. pyogenes*, *S. agalactiae*, and *S. pneumoniae* possess capsules that resist [[Phagocytosis|phagocytosis]]. The capsule of *S. pyogenes* is made of [[hyaluronic acid]].
*   **M protein**: Expressed on the surface of *S. pyogenes*, it actively prevents bacterial phagocytosis. Nephritogenic strains carry specific M protein variants that contribute to post-infectious complications.
*   **Complement C5a peptidase**: Produced by *S. pyogenes* to degrade the chemotactic peptide C5a, preventing the recruitment of [[Leukocyte Classification#Neutrophils|neutrophils]].

**2. Toxin Production and Tissue Damage**:
*   **Pyrogenic exotoxin**: A phage-encoded toxin secreted by *S. pyogenes* that causes the characteristic [[fever]] and rash seen in scarlet fever.
*   **Pneumolysin**: Produced by *S. pneumoniae*; this toxin inserts into host cell membranes and lyses cells, greatly exacerbating tissue damage.
*   **[[Metabolic Acidosis|Lactic acid]] and Glucans**: *S. mutans* metabolizes [[sucrose]] into lactic acid, which demineralizes tooth enamel, and secretes high-molecular-weight glucans that promote bacterial aggregation and plaque formation.

---

### Post-Infectious Syndromes (Complications of S. pyogenes)

*Streptococcal infections* (particularly Group A) can trigger immune-mediated, non-suppurative complications:

| Syndrome | Pathogenesis | Key Features |
| :--- | :--- | :--- |
| **Rheumatic Fever** | Triggered by antistreptococcal M protein antibodies and [[T cells]] that cross-react with cardiac proteins. | Follows [[streptococcal pharyngitis]]. Multisystem inflammatory disease affecting the heart (causing [[rheumatic heart disease]]), joints, and CNS. Hallmark diagnostic finding is the presence of Aschoff bodies in the myocardium. |
| **Poststreptococcal Glomerulonephritis** (PSGN) | Caused by deposition of immune complexes (formed between antistreptococcal antibodies and streptococcal antigens) in the renal glomeruli. | Typically arises 1-4 weeks after skin (impetigo) or throat infection with nephritogenic strains. Manifests clinically with [[hematuria]] and [[Systemic hypertension\|hypertension]]. |

> **Mnemonic for *S. pyogenes* (Group A Strep) Diseases:**
> **STREP**
> **S** - Scarlet fever / Skin infections (Erysipelas, Impetigo)
> **T** - Toxic shock syndrome
> **R** - Rheumatic fever
> **E** - [[Enzyme|Enzymes]] (C5a peptidase) / Exotoxins
> **P** - Pharyngitis / Poststreptococcal glomerulonephritis

---

### Laboratory Diagnosis
*   **Gram Stain**: Reveals gram-positive cocci arranged in chains or pairs.
*   **Bacterial Culture**: Grown on enriched media like blood agar to assess haemolytic patterns ($\alpha$, $\beta$, $\gamma$).
*   **Rapid Streptococcal Antigen Test**: Widely used for the rapid diagnosis of streptococcal pharyngitis directly from throat swabs.
*   **Serological Tests**: Detection of specific antibodies (e.g., anti-streptolysin O (ASO), anti-DNAse B) is useful for diagnosing post-infectious complications like rheumatic fever and PSGN.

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
