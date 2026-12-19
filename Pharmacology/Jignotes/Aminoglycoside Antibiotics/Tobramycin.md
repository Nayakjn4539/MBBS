---
status: pending
tags: []
subject: Pharmacology
topic: Aminoglycoside Antibiotics
up: 978
---

# Tobramycin

Tobramycin is a potent bactericidal antibiotic belonging to the class of aminoglycoside antibiotics. It was originally isolated from the soil actinomycete *Streptomyces tenebrarius*. It shares a nearly identical pharmacokinetic and toxicity profile with [[gentamicin]] but possesses distinct antibacterial advantages and disadvantages.

> [!warning] Diagram Alert
> Flowchart showing the mechanism of action of Tobramycin on the bacterial 30S ribosomal subunit and the resulting concentration-dependent bacterial cell death

#### Mechanism of Action
Like other [[aminoglycosides]], tobramycin is a fast-acting bactericidal agent that primarily targets bacterial protein synthesis:
*   **Active Transport:** Enters the bacterial cell via an oxygen-dependent active transport mechanism (making it ineffective against anaerobic bacteria).
*   **Ribosomal Binding:** Irreversibly binds to the 30S ribosomal subunit inside the bacterium.
*   **Protein Synthesis Inhibition:** It blocks the initiation of protein synthesis, blocks further translation, and causes misreading of [[Transcription|messenger RNA]] (mRNA), leading to the production of abnormal, non-functional proteins.
*   **Concentration-Dependent Killing:** Efficacy is closely linked to the peak concentration achieved above the Minimum Inhibitory Concentration (MIC). 
*   **Post-Antibiotic Effect (PAE):** Continues to suppress bacterial growth even after plasma levels of the drug have fallen below the MIC.

#### Antibacterial Spectrum
Tobramycin is highly active against aerobic [[Bacterial Classification#Gram-Negative Bacilli|Gram-negative bacilli]]. 
*   **Highly Susceptible Organisms:** *[[Pseudomonas aeruginosa]]*, *Proteus mirabilis*, *[[Escherichia coli]]*, *Klebsiella pneumoniae*, and *Enterobacter* species.
*   **Special Clinical Edge:** It is **2 to 4 times more active** against *Pseudomonas aeruginosa* and *Proteus* species compared to gentamicin.
*   **Lack of Efficacy:** It is generally ineffective against anaerobes, atypical bacteria, and possesses limited utility against Gram-positive cocci on its own. 

#### Pharmacokinetics
*   **Absorption:** Highly polar and water-soluble; hence, oral absorption is negligible (<1%). Administered via intravenous infusion, intramuscular injection, inhalation (aerosol), or topically (eye drops).
*   **Distribution:** Distributes well into extracellular fluids but penetrates poorly into the [[cerebrospinal fluid]] (CSF) and Blood-Brain Barrier. Concentrates highly in the renal cortex and [[inner ear]] fluid. 
*   **Metabolism & Excretion:** Not metabolized by the liver. It is excreted completely unchanged in the urine via [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]]. 
*   **Half-life:** Approximately 2 to 3 hours in patients with normal [[Renal Function Tests|renal function]], but can be significantly prolonged in [[Acute renal failure|renal failure]] requiring dose adjustments.
*   **Dosing Strategy:** High-dose, extended-interval dosing (once-daily dosing) is preferred to maximize concentration-dependent killing and minimize toxicity.

#### Clinical Indications
1. **Severe Gram-Negative Infections:** Used in [[Sepsis|septicemia]], nosocomial pneumonia, and severe [[Treatment of Urinary Tract Infections|urinary tract infections]] caused by *Pseudomonas* and *Proteus*.
2. **Cystic Fibrosis:** Administered via inhalation (nebulizer) to treat chronic *Pseudomonas aeruginosa* infections in patients with [[cystic fibrosis]].
3. **Ophthalmic Infections:** Used topically as eye drops or ointments (0.3%) for superficial eye infections like [[Hyperacute bacterial Conjunctivitis#Bacterial Conjunctivitis|bacterial conjunctivitis]].

#### Tobramycin vs. Gentamicin
| Feature | Tobramycin | Gentamicin |
| :--- | :--- | :--- |
| **Source** | *Streptomyces tenebrarius* | *Micromonospora purpurea* |
| **Anti-Pseudomonal Activity** | 2-4 times **more active** | Less active than Tobramycin |
| **Enterococcal Synergy** | **Not effective** for combining with penicillin | Highly effective synergy with penicillin for enterococcal endocarditis |
| **Ototoxicity/Nephrotoxicity** | Slightly lower incidence compared to Gentamicin | Higher relative risk of toxicity |

#### Adverse Effects
The toxicities of tobramycin are dose- and duration-dependent. 
*   **[[Ototoxicity]]:** Affects both the vestibular apparatus (vertigo, ataxia) and the cochlea (high-frequency [[hearing loss]], [[tinnitus]]). Damage can be irreversible.
*   **Nephrotoxicity:** Causes damage to the proximal renal tubules, manifesting as elevated serum creatinine, [[proteinuria]], and loss of concentrating ability. Unlike ototoxicity, this is largely reversible upon drug discontinuation.
*   **Neuromuscular Blockade:** High doses can inhibit presynaptic acetylcholine release and block postsynaptic receptor sites, leading to respiratory paralysis or muscle weakness. Can be reversed by intravenous calcium gluconate or neostigmine.
*   **Teratogenicity:** Can cross the placental barrier and cause congenital deafness (fetal ear damage). 

#### Drug Interactions
*   **Synergism:** Exhibits potent synergy when combined with Beta-lactam antibiotics for serious Gram-negative infections (by breaking down the cell wall to allow easier entry of the aminoglycoside).
*   **Increased Ototoxicity/Nephrotoxicity:** Risk multiplies when used concurrently with [[loop diuretics]] (e.g., [[furosemide]], ethacrynic acid), [[vancomycin]], [[amphotericin B]], or [[cisplatin]].
*   **Neuromuscular Blockers:** Potentiates the effects of non-depolarizing skeletal muscle relaxants (e.g., pancuronium, vecuronium).

> **Mnemonic:** Toxicity of Aminoglycosides = **NNO**
> **N** - Nephrotoxicity
> **N** - Neuromuscular blockade
> **O** - Ototoxicity

> **Mnemonic for Tobramycin Specifics:** **TOBRA**
> **T** - Treats **T**ough Gram-negatives
> **O** - **O**xygen required for uptake
> **B** - **B**reathing treatments (Inhaled for Cystic Fibrosis)
> **R** - **R**enal clearance (Monitor Creatinine)
> **A** - **A**eruginosa (*Pseudomonas*) specialist!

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
