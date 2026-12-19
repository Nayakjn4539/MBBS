---
status: pending
tags: []
subject: Pharmacology
topic: Antimicrobials
up: 884
---

# Cephalosporin

### Chemistry and Origin
Cephalosporins are a major class of $\beta$-lactam antibiotics originally derived from *Cephalosporium acremonium*, a fungus isolated from the sea near a sewer outlet off the Sardinian coast in 1948. 
*   **Nucleus**: The core chemical structure is 7-aminocephalosporanic acid, which consists of a $\beta$-lactam ring fused to a dihydrothiazine ring.
*   **Modifications**: Addition of different side chains at position 7 of the $\beta$-lactam ring alters the antibacterial spectrum, whereas modifications at position 3 of the dihydrothiazine ring affect pharmacokinetic properties.

### Mechanism of Action
Like all $\beta$-lactam antibiotics, cephalosporins are bactericidal agents.
*   They bind to specific penicillin-binding proteins (PBPs) located inside the bacterial cell envelope.
*   This binding disrupts the cross-linking of the peptidoglycan layer, ultimately inhibiting bacterial cell wall synthesis.
*   This structural weakening leads to osmotic susceptibility and death of the susceptible microorganisms.

### Classification and Generations
Cephalosporins are traditionally classified into "generations" based on their [[Tobramycin#Antibacterial Spectrum|antibacterial spectrum]] and sequence of development.

> [!warning] Diagram Alert
> Flowchart illustrating the evolution of cephalosporin generations from narrow Gram-positive coverage in the first generation to expanded Gram-negative, antipseudomonal, and anti-MRSA coverage in later generations.

| Generation | Representative Drugs | Antibacterial Spectrum & Key Features |
| :--- | :--- | :--- |
| **First Generation** | Cefazolin, Cephalexin, Cefadroxil, Cephradine | High activity against Gram-positive bacteria (e.g., *Streptococci*, *Staphylococci*) and weaker activity against Gram-negative bacteria (*E. coli*, *Klebsiella*). Susceptible to staphylococcal $\beta$-lactamase. |
| **Second Generation** | Cefaclor, Cefuroxime axetil, Cefoxitin, Cefotetan, Loracarbef, Cefprozil | Extended coverage against Gram-negative bacteria. Cefoxitin and Cefotetan specifically offer coverage against anaerobic organisms (e.g., *Bacteroides*). |
| **Third Generation** | [[Antibacterials that Inhibit Cell Wall Synthesis\|Ceftriaxone]], Cefotaxime, Ceftazidime, Cefoperazone, Cefixime, Cefdinir, Ceftibuten, Cefpodoxime proxetil | Highly active against Gram-negative bacteria. Penetrate well into the [[cerebrospinal fluid]] (CSF). Ceftazidime and Cefoperazone are uniquely active against *[[Pseudomonas aeruginosa]]*. |
| **Fourth Generation** | Cefepime, Cefpirome | Broadest spectrum; highly resistant to $\beta$-lactamases. Excellent activity against *Pseudomonas aeruginosa* and *Enterobacter*. |
| **Advanced / Fifth Generation** | Ceftaroline fosamil, [[Fifth Generation Cephalosporins#Ceftobiprole medocaril\|Ceftobiprole medocaril]] | Specially engineered to target Methicillin-resistant Staphylococcus aureus (MRSA) and penicillin-resistant *Streptococcus pneumoniae* by binding to altered PBPs (e.g., PBP2a in MRSA). |

### Pharmacokinetics
*   **Administration**: Many agents must be administered parenterally (IV or IM) (e.g., Cefazolin, Ceftriaxone, Cefepime), while others are formulated for oral use (e.g., Cephalexin, Cefaclor, Cefixime).
*   **Distribution**: They are widely distributed in the body. Notably, Ceftriaxone, Cefotaxime, Ceftazidime, and Cefepime can penetrate inflamed meninges in sufficient concentrations to treat CNS infections. Oral third-generation agents generally achieve low CSF levels.
*   **Excretion**: 
    *   Most cephalosporins are excreted primarily unchanged by the kidneys via [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]] and [[tubular secretion]]. Their dosages must be reduced in patients with renal insufficiency.
    *   *Exceptions*: Ceftriaxone has mixed renal/nonrenal elimination. Cefoperazone and Cefpiramide are excreted predominantly in the bile.
    *   *Mnemonic*: **C**eftriaxone and **C**efoperazone are **C**leared via the **C**ommon bile duct (liver), so they do not require strict dose adjustment in renal failure.

### Adverse Effects
*   **Hypersensitivity**: Allergic reactions (rashes, fever, anaphylaxis) can occur. While they share the $\beta$-lactam ring with penicillins, the cross-reactivity is relatively low. 
*   **Gastrointestinal**: Diarrhea and GI upset are common. Use of broad-spectrum agents carries a risk of superinfection, particularly *[[Clostridium difficile]]* pseudomembranous enterocolitis.
*   **Coagulation & Alcohol Interactions**: Cefoperazone contains a specific side chain that causes hypoprothrombinaemia (bleeding tendencies) and can trigger a disulfiram-like reaction when consumed with alcohol.

### Clinical Uses
*   **Surgical Prophylaxis**: Cefazolin is the preferred parenteral agent, typically given 30–60 minutes prior to surgery (including orthopedic and cardiovascular procedures with prostheses).
*   **Bacterial Meningitis**: Intravenous Cefotaxime or Ceftriaxone are first-line empirical therapies. Ceftazidime (combined with gentamicin) is used specifically for *Pseudomonas* meningitis.
*   **Typhoid Fever**: Intravenous Ceftriaxone and Cefoperazone are highly reliable, fast-acting therapies, preferred over fluoroquinolones for empirical therapy (especially in children) due to rising resistance.
*   **Gonorrhea**: A single dose of Ceftriaxone is a first-choice drug for treating [[gonorrhea]], including strains producing penicillinase.
*   **Hospital-Acquired Infections**: Cefepime, Ceftazidime, and Cefoperazone are commonly deployed against severe Gram-negative septicemias, including those caused by *Pseudomonas aeruginosa*.
*   **MRSA Infections**: Ceftaroline and Ceftobiprole are utilized for complicated skin/soft tissue infections and pneumonias where [[Staphylococcal infections|MRSA]] is suspected.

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
