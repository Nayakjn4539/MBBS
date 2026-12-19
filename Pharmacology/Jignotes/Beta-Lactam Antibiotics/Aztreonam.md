---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 965
---

# Aztreonam

### Aztreonam (Monobactam)

Aztreonam is the only commercially available member of the [[monobactam]] class of antibiotics. It is a unique beta-lactam antibiotic characterized by a solitary, unfused beta-lactam ring, contrasting with the fused-ring structures seen in penicillins and cephalosporins. 

> [!warning] Diagram Alert
> chemical structure of aztreonam highlighting the isolated beta-lactam ring compared to the fused bicyclic rings of penicillins and cephalosporins

#### Mechanism of Action
Like all beta-lactams, aztreonam exerts its bactericidal effect by binding to specific penicillin-binding proteins (PBPs). This binding disrupts bacterial cell wall synthesis, compromising the structural integrity of the cell and ultimately leading to bacterial lysis and death.

#### Antimicrobial Spectrum
The antimicrobial activity of aztreonam is highly specific and narrow, making it an excellent targeted therapy for certain resistant organisms.
*   **Highly Active Against:** Aerobic gram-negative pathogens, including Enterobacteriaceae and [[Pseudomonas aeruginosa]].
*   **Lacks Activity Against:** Gram-positive organisms and anaerobes.
*   **Enzyme Stability:** It is generally stable to metallo-beta-lactamase enzymes, giving it a growing role in the treatment of organisms producing these destructive enzymes.

#### Clinical Uses and Indications
*   **Penicillin-Allergic Patients:** Aztreonam is the beta-lactam of choice for treating severe gram-negative infections (like complicated urinary tract infection) in patients with a history of severe penicillin allergy, including [[anaphylaxis]]. It has a very low immunogenic potential and shows almost zero cross-reactivity with antibodies induced by other beta-lactams (penicillins, cephalosporins, or carbapenems).
*   **Metallo-β-Lactamase Infections:** Because co-production of aztreonam-hydrolyzing enzymes can sometimes occur in these pathogens, aztreonam is often safely coadministered with ceftazidime/avibactam to neutralize this threat.
*   **Cystic Fibrosis:** An inhalation formulation of aztreonam is specifically utilized to reduce the frequency of Pseudomonas-associated pulmonary exacerbations in patients suffering from [[cystic fibrosis]].

#### Pharmacokinetics & Administration
| Pharmacokinetic Parameter | Description |
| :--- | :--- |
| **Routes of Administration** | Intravenous injection (IV), intramuscular injection (IM), and Inhalation. |
| **Excretion** | Predominantly cleared by the kidneys. It can accumulate to toxic levels in patients with [[Acute renal failure\|renal failure]], thus necessitating careful dose adjustments. |

#### Dosage Guidelines
*   **Adults:** 0.5–2 g IV or IM every 6–12 hours.
*   **Pediatric Patients:** 30 mg/kg IV or IM every 6–8 hours.

#### Adverse Effects
Aztreonam is considered relatively nontoxic and is generally well tolerated. However, the following side effects may occur:
*   **Local Reactions:** Phlebitis at the IV injection site.
*   **Dermatological:** Skin rash.
*   **Hepatic:** Abnormal liver function tests and [[Alcohol Toxicity|hepatotoxicity]] (this is especially noted in infants and young children).
*   **Cross-Reactivity Caveat:** While it does not cross-react with most beta-lactams, aztreonam shares a similar or identical side chain with ceftazidime, ceftolozane, and cefiderocol. Caution is required if a patient has a specific hypersensitivity to these agents.

#### Mnemonic for Aztreonam
Remember the key features of Aztreonam with the word **AZTREONAM**:
*   **A**erobic Gram-Negatives exclusively
*   **Z**ero activity against Gram-positives or anaerobes
*   **T**hink *Pseudomonas aeruginosa*
*   **R**enal dose adjustment required
*   **E**xcellent for penicillin-anaphylaxis patients
*   **O**nly commercially available Monobactam
*   **N**o cross-reactivity (except maybe ceftazidime)
*   **A**erosolized/Airway use (inhalation for cystic fibrosis)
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
