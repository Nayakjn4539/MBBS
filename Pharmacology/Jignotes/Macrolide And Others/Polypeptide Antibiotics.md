---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 997
---

# Polypeptide Antibiotics

### Overview of Polypeptide Antibiotics
Polypeptide antibiotics are a class of antimicrobial agents with a diverse range of chemical structures and mechanisms of action. Clinically, their systemic use has historically been limited due to significant toxicities. However, with the rise of multidrug-resistant (MDR) bacterial strains, they have experienced a major resurgence as "salvage therapy." 

The major drugs in this class include the Polymyxins ([[Polymyxin B]] and [[Colistin]]) and [[Bacitracin]].

> [!warning] Diagram Alert
> Flowchart illustrating the distinct mechanisms of action of Bacitracin (inhibiting cell wall synthesis via bactoprenol) and Polymyxins (disrupting the outer bacterial cell membrane)

---

### 1. Polymyxins (Polymyxin B and Colistin)
There are only two forms of polymyxin currently in clinical use: **Polymyxin B** and **Colistin** (also known as Polymyxin E). They primarily target the bacterial cell envelope of Gram-negative pathogens.

#### Mechanism of Action
*   Polymyxins act as cationic detergents. 
*   They bind to the cell membrane of Gram-negative bacteria, disrupting its osmotic properties and leading to the leakage of intracellular contents and subsequent cell death (rapidly bactericidal).

#### Antimicrobial Spectrum
*   Highly active against aerobic **Gram-negative bacteria**.
*   Crucial for treating **multidrug-resistant (MDR)** organisms, particularly *[[Pseudomonas aeruginosa]]*, *[[Gram Negative Bacilli infections#Acinetobacter baumannii|Acinetobacter baumannii]]*, and various Enterobacteriaceae.

#### Pharmacokinetics and Administration
*   **Polymyxin B**: Available in parenteral, ophthalmic, otic, and topical preparations. It is the preferred agent for most systemic infections.
*   **Colistin (Polymyxin E)**: Administered as a prodrug called **colistimethate sodium (CMS)**. It can be given intravenously or inhaled via a nebulizer. CMS is specifically recommended for infections originating in the urinary tract because of its renal excretion profile.

#### Therapeutic Uses
*   **Systemic Salvage Therapy**: Used intravenously for severe, life-threatening MDR Gram-negative infections (e.g., bacteremia, pneumonia, meningitis, ventriculitis, bone/joint infections) when safer alternatives are ineffective or unavailable.
*   **Combination Therapy**: Often combined with carbapenems, [[tetracyclines]], or [[aminoglycosides]] to enhance efficacy and prevent resistance.
*   **Inhalation**: Inhaled Colistin is utilized for prophylaxis and as an adjunctive treatment for pneumonia in high-risk patients, such as those with [[cystic fibrosis]] or lung transplants.
*   **Topical Uses**: Often combined with [[Neomycin]] and Bacitracin (e.g., in over-the-counter Neosporin ointments) for superficial skin infections. Also used in bladder irrigation to prevent catheter-associated bacteriuria.

#### Adverse Effects
Systemic use is highly restricted by a narrow therapeutic index:
1.  **Nephrotoxicity**: Dose-dependent kidney damage (manifesting as elevated creatinine/BUN).
2.  **Neurotoxicity**: Presents as dizziness, slurred speech, paresthesias, and muscle weakness.
3.  **Neuromuscular blockade**: Can cause or exacerbate respiratory paralysis, especially when combined with other neuromuscular blocking agents.

**Mnemonic:** Polymyxin **3 N's** of Toxicity
*   **N**ephrotoxicity
*   **N**eurotoxicity
*   **N**euromuscular blockade

---

### 2. Bacitracin
Bacitracin is a mixture of related cyclic polypeptides produced by *Bacillus subtilis*. Due to extreme systemic toxicity, it is almost exclusively restricted to topical administration.

#### Mechanism of Action
*   Inhibits late-stage bacterial cell wall synthesis.
*   Specifically blocks the dephosphorylation of **bactoprenol** (the lipid carrier molecule that transports peptidoglycan subunits across the cell membrane).

#### Antimicrobial Spectrum
*   Highly active against **Gram-positive bacteria** (e.g., *Staphylococcus* and *Streptococcus* species).

#### Therapeutic Uses
*   **Topical Application**: Commonly applied as an ointment to prevent or treat superficial skin and soft-tissue infections.
*   **Carrier Eradication**: Applied to the anterior nares to eradicate Staphylococcal nasal carriers.
*   **Combination Therapy**: Widely available in triple-antibiotic ointments combined with Polymyxin B (to cover Gram-negatives) and Neomycin (broad-spectrum).

#### Adverse Effects
*   **Severe Nephrotoxicity**: Occurs if administered systemically (which is why parenteral use is practically obsolete).
*   **Hypersensitivity**: Allergic contact dermatitis can occur with topical use.

---

### 3. Comparison of Key Polypeptide Antibiotics

| Feature | Polymyxins (B & E) | Bacitracin |
| :--- | :--- | :--- |
| **Primary Target Organisms** | Gram-negative bacteria (MDR strains) | Gram-positive bacteria (Staph/Strep) |
| **Mechanism of Action** | Disrupts cell membrane (detergent effect) | Inhibits cell wall synthesis (bactoprenol) |
| **Systemic Use** | Yes (as salvage therapy for MDR infections) | No (too toxic) |
| **Major Toxicity** | Nephrotoxicity, Neurotoxicity | Severe Nephrotoxicity (if given systemically) |
| **Common Route(s)** | IV, Inhalation, Topical | Topical (ointments, ophthalmic) |

---

### Drug Interactions
*   **Neuromuscular Blockers**: Polypeptide antibiotics strongly potentiate both competitive (non-depolarizing) and depolarizing skeletal muscle relaxants, increasing the risk of prolonged apnea and respiratory failure.
*   **Nephrotoxic Agents**: Concurrent administration with other nephrotoxic drugs (like aminoglycosides, [[vancomycin]], or [[amphotericin B]]) dramatically increases the risk of acute renal failure.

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
