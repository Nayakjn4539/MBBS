---
status: pending
tags: []
subject: Pharmacology
topic: Antimicrobials
up: 890
---

# Polymyxin

### Overview of Polymyxins
Polymyxins are a class of polypeptide antibiotics that primarily target the cell envelope of aerobic gram-negative bacteria. Because of their significant systemic toxicities, they were historically replaced by safer alternatives but have recently re-emerged as crucial salvage therapy for multidrug-resistant infections.

### Types of Polymyxins
Only two forms of Polymyxins are in clinical use today:
*   **[[Polymyxin B]]** 
*   **Polymyxin E** (commonly known as **[[Colistin]]**)

> [!warning] Diagram Alert
> mechanism of action of polymyxins disrupting the outer membrane of gram-negative bacteria

### Mechanism of Action
*   **Target:** Bacterial cell envelope
*   **Action:** Polymyxins act as cationic detergents. They bind to the bacterial cell membrane, disrupting its structure and altering permeability. This disruption leads to the leakage of intracellular contents and subsequent [[cell death]] (bactericidal activity).

### Antimicrobial Spectrum
Polymyxins possess a narrow spectrum of activity, limited almost exclusively to gram-negative bacteria. 
*   **Highly Susceptible Organisms:** 
    *   *[[Pseudomonas aeruginosa]]*
    *   *[[Acinetobacter Infections|Acinetobacter]]* species
    *   *[[Escherichia coli]]*
    *   *[[Klebsiella]]* species
    *   *Enterobacter* species
    *   *[[Enteric Fever|Salmonella]]* and *[[Shigella]]* 

### Pharmacokinetics & Preparations
Polymyxins are not absorbed orally and must be administered via specific routes depending on the site of infection.

| Drug | Formulations | Pharmacokinetic/Clinical Notes |
| :--- | :--- | :--- |
| **Polymyxin B** | Parenteral preparations, ophthalmic preparations, otic preparations, topical preparations | Preferred for most **systemic infections** (e.g., bacteremia, meningitis). Can be used for bladder irrigation. |
| **Colistin** | Administered as a prodrug: **Colistimethate sodium** (CMS) (IV or nebulized) | CMS is renally cleared. Preferred over Polymyxin B specifically for **[[Treatment of Urinary Tract Infections\|urinary tract infections]]**. Also used as an inhalation therapy. |

### Clinical Uses

#### 1. Systemic Therapy (Salvage Therapy)
Due to toxicity risks, systemic use is strictly reserved for severe, life-threatening multidrug-resistant infections where less toxic antimicrobials are ineffective. 
*   Often used in combination with other agents (e.g., carbapenems, [[aminoglycosides]], or [[tetracyclines]]).
*   Used to treat bacteremia, [[pneumonia]], bone infections, joint infections, [[Infective Endocarditis|endocarditis]], meningitis, and ventriculitis.

#### 2. Topical Applications
*   Often combined with **[[Bacitracin]]** (to cover gram-positive organisms) and **[[Neomycin]]**.
*   **Indications:** Superficial skin infections, burns, [[otitis externa]], [[conjunctivitis]], and corneal ulcers caused by *Pseudomonas* and other gram-negative bacilli.

#### 3. Inhalation Therapy
*   **Nebulized Colistin** is used as an adjunct treatment for pneumonia and for prophylaxis against respiratory infections in high-risk patients, such as those with [[cystic fibrosis]] or lung transplants. 

#### 4. Oral Therapy
*   Used for treating gram-negative bacillary [[Epidemiology & control of acute diarrheal disease|diarrhea]] (e.g., caused by *Escherichia coli*, *Salmonella*, *Shigella*) especially in infants and children. Because they are not absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], they act locally in the gut lumen.

#### 5. Bladder Irrigation
*   A dilute solution of Polymyxin B and Neomycin can be used for continuous irrigation of the [[urinary bladder]] to prevent bacteriuria and bacteremia in patients with indwelling catheters.

### Adverse Effects
Systemic administration of Polymyxins is heavily limited by two major dose-dependent toxicities:

1.  **Nephrotoxicity**: Damage to the kidneys is the most common severe side effect. Careful dosing and renal monitoring are absolutely critical.
2.  **Neurotoxicity**: Can manifest as:
    *   Slurred speech
    *   Muscle weakness
    *   Dizziness and paresthesias
    *   Potential for neuromuscular blockade (can lead to respiratory paralysis).

**Mnemonic to remember Polymyxin Toxicity:**
> **"Polymyxins say NN-o!"**
> **N** - **N**ephrotoxicity
> **N** - **N**eurotoxicity (weakness, slurred speech)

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
