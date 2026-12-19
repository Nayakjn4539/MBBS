---
status: pending
tags: []
subject: Microbiology
topic: Cns
up: 465
---
# Listeriosis

### Listeriosis of the [[Central Nervous System]]

**[[Listeria monocytogenes]]** is a facultative, intracellular gram-positive bacillus responsible for causing life-threatening Central Nervous System (CNS) infections, primarily meningitis and [[Acute Bacterial Meningitis|meningoencephalitis]], particularly in specific high-risk populations.

#### 1. Etiological Agent Characteristics
*   **Morphology:** Small, slender, gram-positive coccobacilli (can sometimes appear as diplobacilli or short chains). Often mistaken for harmless diphtheroids or Streptococcus Pneumoniae on a Gram stain.
*   **Motility:** Exhibits characteristic **tumbling motility** in liquid media at 25°C, but is non-motile at 37°C.
*   **Respiration:** Aerobe or facultative anaerobe.
*   **Enzymes:** [[Catalase]] positive (differentiates it from Streptococcus), Oxidase negative.
*   **Hemolysis:** Produces a narrow zone of **beta-hemolysis** on blood agar.
*   **Cold Enrichment:** Uniquely capable of survival and multiplication at refrigerator temperatures (4°C).

#### 2. Pathogenesis and CNS Invasion
Infection is classically foodborne. The bacteria penetrate the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] and disseminate hematogenously (via the bloodstream) to cross the Blood-Brain Barrier or placenta. 

*   **Intracellular Survival:** Organisms are phagocytosed by [[macrophages]] and epithelial cells.
*   **Phagosome Escape:** It secretes **listeriolysin O** (a pore-forming toxin) to escape the phagocytic vacuole and enter the host cell [[cytosol]].
*   **Cell-to-Cell Spread:** Utilizes host actin to form an **actin comet tail** (via the bacterial protein ActA), propelling the bacteria directly into adjacent cells, entirely evading extracellular [[Antibody]] and [[Leukocyte Classification#Neutrophils|neutrophils]].

> [!warning] Diagram Alert
> Pathogenesis of Listeria monocytogenes showing phagocytosis, escape from the phagolysosome via listeriolysin O, and actin-based cell-to-cell motility

#### 3. Clinical Manifestations (CNS)
Listeria monocytogenes does not typically cause severe disease in healthy, immunocompetent adults. It is an opportunistic pathogen that targets specific groups with compromised [[Cell Mediated Immunity]].

**High-Risk Target Populations**
*   **Neonates:** 
    *   *Late-onset neonatal listeriosis:* Acquired from the maternal genital tract or environment during/after birth. Presents typically >5 days post-birth.
    *   *Most common presentation:* Neonatal meningitis.
*   **Pregnant Women:** Often experience a mild "flu-like" illness, but bacteremia leads to transplacental transmission causing fetal infection, [[abortion]], or meningitis in the newborn.
*   **Elderly Patients (>60 years):** Second most common cause of bacterial meningitis in this age group.
*   **Immunocompromised Individuals:** Patients with [[HIV  AIDS|HIV]], malignancy, [[diabetes mellitus]], or those on [[Common pre-operarive problems and management#Steroid Therapy|steroid therapy]] and [[immunosuppressants]] (especially renal transplant patients).

**Neurological Symptoms**
*   Acute to subacute onset of fever, headache, stiff neck, and altered mental status.
*   Can also present as meningoencephalitis, [[brain abscess]], or localized brainstem infection (rhombencephalitis).

> **Mnemonic: Vulnerable Groups for Listeria**
> **"NEIP"**
> **N**eonates
> **E**lderly
> **I**mmunocompromised
> **P**regnant women

#### 4. Laboratory Diagnosis
Prompt laboratory identification is critical due to the high mortality rate of untreated bacterial meningitis.

| Diagnostic Test | Findings / Characteristics |
| :--- | :--- |
| **[[Cerebrospinal Fluid]] (CSF) Analysis** | High opening pressure, elevated CSF protein, decreased CSF glucose. Pleocytosis (typically high neutrophils, but can sometimes be mononuclear/lymphocytic, confusing the picture). |
| **Gram Stain** | Direct smear of [[Organization Of Nervous System\|CSF]] shows gram-positive coccobacilli (often intracellular). Bacteria may be scanty and easily missed. |
| **Culture** | Cultured from [[blood]] or CSF on blood agar. Forms small colonies with a narrow zone of beta-hemolysis. Uses cold enrichment technique to isolate from mixed flora. |
| **Biochemical Tests** | Positive [[Biochemical Tests for bacterial Identification#Catalase Test\|Catalase test]]. Positive [[CAMP test and Reverse CAMP test#CAMP Test\|CAMP test]] (produces enhanced block-like hemolysis when streaked perpendicular to *Staphylococcus aureus*). |
| **Motility Test** | Wet mount from broth shows tumbling motility at 25°C. |

#### 5. Treatment and Management
*Listeria* exhibits intrinsic resistance to all cephalosporins (a common empirical treatment for other forms of meningitis). Therefore, specific targeted therapy must be initiated.

*   **Drug of Choice:** Intravenous **[[Ampicillin]]** or **[[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin G]]**.
*   **Synergistic Therapy:** Ampicillin is frequently combined with an aminoglycoside (e.g., **[[Gentamicin]]**) for enhanced bactericidal effect, especially in severe CNS infections.
*   **Alternative Therapy (for penicillin-allergic patients):** **Trimethoprim-sulfamethoxazole** (Cotrimoxazole).

#### 6. Prevention
*   No vaccine is available.
*   Prevention relies exclusively on dietary modifications for high-risk groups:
    *   Avoid consuming unpasteurized dairy products (e.g., soft cheeses).
    *   Thoroughly cook raw meat and wash raw vegetables.
    *   Avoid cold deli meats and refrigerated pates or meat spreads unless reheated until steaming.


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
