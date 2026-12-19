---
status: pending
tags: []
subject: Physiology
topic: Renal Tubular Reabsorption And Secretion
up: 335
---
# Secretions of Proximal tubule

### Secretion of Organic Acids and Bases in the Proximal Tubule

The proximal tubule is a critical site for the active secretion of various organic acids (anions) and organic bases (cations). This secretory function is vital for the rapid elimination of metabolic waste products, environmental toxins, and pharmaceutical agents (xenobiotics) from the body.

#### Physiological Significance of Secretion
*   **Clearance of Protein-Bound Substances**: Many toxic compounds and drugs are highly bound to [[plasma proteins]] (like [[albumin]]) and are therefore not readily filtered by the glomerular capillaries. Secretion from the [[peritubular capillaries]] into the tubular fluid bypasses this limitation, ensuring rapid elimination.
*   **Rapid Excretion**: The combination of [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]] and active [[tubular secretion]], coupled with an almost total lack of reabsorption for these substances, allows the kidneys to rapidly clear them from the blood.
*   **Homeostasis**: Prevents the toxic accumulation of endogenous byproducts of metabolism (e.g., urate, [[bile salts]]). 

> [!warning] Diagram Alert
> cellular transport mechanism of organic anions and cations across the basolateral and apical membranes of the proximal tubule

#### Categorization of Secreted Substances

The substances actively secreted by the proximal tubule can be broadly divided into organic anions (acids) and organic cations (bases). These involve specific, relatively non-selective [[transport proteins]] that can handle a wide variety of molecules.

| Substance Category | Endogenous (Metabolic Byproducts) | Exogenous (Drugs & Xenobiotics) |
| :--- | :--- | :--- |
| **Organic Anions (Acids)** | Bile salts, Oxalate, Urate, [[Adenylyl Cyclase-cAMP System\|cAMP]], cGMP, [[Prostaglandins]] (PGE2, PGF2α), Vitamins (ascorbate, [[Folate\|folate]]) | Para-aminohippuric acid (PAH), [[Antibacterials that Inhibit Cell Wall Synthesis\|Penicillin]], [[Aspirin (Acetyl Salicylic Acid)\|Salicylates]] (aspirin), [[Furosemide]], [[Thiazide diuretics]] (e.g., Chlorothiazide), [[Acetazolamide]], NSAIDs (e.g., [[indomethacin]]), Probenecid |
| **Organic Cations (Bases)** | [[Kidney function tests\|Creatinine]], [[Dopamine Precursor - Levodopa\|Dopamine]], [[Epinephrine]], [[Norepinephrine]] | [[Morphine]], [[Cimetidine]], [[Atropine]], Amiloride, [[Procainamide]], [[Quinine]], Isoproterenol |

#### Clinical and Applied Physiology

**1. Estimation of Renal Plasma Flow (RPF)**
*   **Para-aminohippuric acid (PAH)** is an organic anion that is secreted so rapidly that a healthy individual can clear about 90% of it from the plasma in a single pass through the kidneys.
*   Because it is almost completely cleared, the PAH clearance rate is classically used in clinical physiology to estimate Renal Plasma Flow (RPF).

**2. Transporter Competition and Drug Interactions**
*   Since the secretory pathways for organic anions and cations have low specificity, different drugs often compete for the same membrane transporters.
*   *Anion Competition:* Infusing PAH or Probenecid can competitively inhibit the secretion of Penicillin. Historically, during World War II when penicillin was scarce, it was co-administered with probenecid or hippurates to reduce its renal excretion and prolong its therapeutic half-life in the blood.
*   *Cation Competition:* The administration of Cimetidine (an H2 antagonist) competes with Procainamide (an antiarrhythmic drug) for the same organic cation secretory pathway. This can elevate plasma concentrations of both drugs to potentially toxic levels.

**3. Gout and Uric Acid Secretion**
*   Urate (uric acid) is both secreted and reabsorbed in the proximal tubule. In conditions like gout, managing the plasma uric acid level often involves drugs (like Probenecid) that manipulate these proximal tubular transport mechanisms to promote net excretion (uricosuria). 

**4. Renal Failure and Toxicity**
*   In conditions of compromised [[Renal Function Tests|renal function]] (e.g., [[chronic kidney disease]]), the ability of the proximal tubule to secrete these organic compounds is severely reduced. 
*   This impairment leads to the dangerous accumulation of endogenous toxins and requires the careful downward adjustment of drug dosages to prevent drug toxicity.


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
