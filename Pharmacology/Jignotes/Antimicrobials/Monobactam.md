---
status: pending
tags: []
subject: Pharmacology
topic: Antimicrobials
up: 886
---

# Monobactam

### Monobactams 

**Overview**
*   Monobactams are a unique class of beta-lactam antibiotics characterized by a monocyclic structure, meaning the beta-lactam ring is isolated and not fused to another ring structure.
*   [[Aztreonam]] is the only commercially available drug in this antimicrobial class.

> [!warning] Diagram Alert
> structural comparison of a monobactam showing the isolated beta-lactam ring versus the fused double-ring structures of penicillins and cephalosporins

**Mechanism of Action**
*   Aztreonam functions by disrupting bacterial cell wall synthesis. 
*   It binds selectively to specific penicillin-binding proteins (PBPs) located within the bacterial cell wall, leading to impaired polymerization, loss of structural integrity, and eventual bacterial cell lysis.

**Antimicrobial Spectrum**
The spectrum of Aztreonam is extremely targeted and narrow compared to other beta-lactams.
*   **Highly Active:** Primarily directed against aerobic gram-negative bacteria, including members of the Enterobacteriaceae family and [[Pseudomonas aeruginosa]].
*   **No Activity:** It completely lacks activity against gram-positive organisms (such as *Staphylococcus* or *Streptococcus*) and anaerobes (such as *Bacteroides fragilis*).

**Pharmacokinetics and Administration**
*   **Routes of Administration:** 
    *   Parenteral: Administered either intravenously (IV) or intramuscularly (IM) for systemic infections.
    *   Inhalation: Available as an inhaled formulation via a nebulizer.
*   **Excretion & Dose Adjustment:** The drug is cleared primarily unchanged in the urine. Because it can accumulate in patients with [[Acute renal failure|renal failure]], dosage reductions are required based on creatinine clearance.

**Clinical Indications**
| Indication | Clinical Rationale |
| :--- | :--- |
| **Severe Beta-Lactam Allergy** | Has a low immunogenic potential and shows little to no cross-reactivity with antibodies induced by [[penicillins]], cephalosporins, or carbapenems. It is a safe alternative for gram-negative coverage in patients with a history of [[anaphylaxis]] to other beta-lactams. |
| **[[Cystic Fibrosis]]** | The inhaled formulation is used specifically to reduce the frequency of *Pseudomonas*-associated pulmonary exacerbations. |
| **Metallo-beta-lactamase Infections** | Aztreonam is generally stable against metallo-beta-lactamases. In severe multidrug-resistant gram-negative infections, it is often co-administered with ceftazidime/avibactam (to protect against co-produced aztreonam-hydrolyzing enzymes). |

*Important Exception in Cross-Reactivity:* While safe in most beta-lactam allergies, Aztreonam shares a very similar or identical side chain with Ceftazidime (as well as ceftolozane and cefiderocol). Cross-reactivity and [[Hypersensitivity#Hypersensitivity Reactions|hypersensitivity reactions]] can occur in patients specifically allergic to these cephalosporins. 

**Adverse Effects**
Aztreonam is generally considered relatively nontoxic, but it can present with the following adverse effects:
*   **Local Reactions:** Phlebitis at the IV injection site.
*   **Dermatological:** Skin rash.
*   **Hepatic:** Occasional elevation in [[liver function tests]]; [[Alcohol Toxicity|hepatotoxicity]] can occur, particularly noted in infants and young children.

**Mnemonic for Aztreonam**
**AZTREONAM**
*   **A**erobic gram-negative bacteria only
*   **Z**ero gram-positive or anaerobic coverage
*   **T**olerated by penicillin-allergic patients (minimal cross-reactivity)
*   **R**ing is singular (Monocyclic beta-lactam ring)
*   **E**nterobacteriaceae and *Pseudomonas* are susceptible
*   **O**nly one commercially available (Aztreonam)
*   **N**ebulized form available for cystic fibrosis
*   **A**ccumulates in renal failure (adjust dose)
*   **M**etallo-beta-lactamase stable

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
