---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 998
---

# Polymyxin B

### Polymyxin B and Related [[Polypeptide Antibiotics]]

Polymyxin B and its closely related counterpart [[Colistin]] (Polymyxin E) are older, basic polypeptide antibiotics that have seen a significant resurgence in clinical use as "salvage therapy" due to the global rise of multidrug-resistant gram-negative bacteria.

> [!warning] Diagram Alert
> mechanism of action of polymyxins showing interaction with the lipopolysaccharide layer and subsequent disruption of the bacterial outer and inner membranes

#### Mechanism of Action
*   **Target:** Bacterial cell membrane (outer and inner membranes of gram-negative bacteria).
*   **Action:** Polymyxin B acts like a cationic detergent. It binds strongly to the negatively charged lipopolysaccharide (LPS) molecules in the outer membrane of [[Bacterial Classification#Gram-Negative Bacilli|gram-negative bacilli]].
*   **Result:** This interaction displaces calcium and magnesium ions, disrupting the integrity of the [[cell membrane]], altering its permeability, and leading to the leakage of intracellular contents and rapid [[cell death]] (highly **bactericidal**). 

#### Antimicrobial Spectrum
These agents possess a narrow spectrum of activity, strictly limited to aerobic gram-negative bacilli. 
*   **Highly Susceptible:** [[Pseudomonas aeruginosa]], [[Gram Negative Bacilli infections#Acinetobacter baumannii|Acinetobacter baumannii]], Klebsiella pneumoniae, and [[Escherichia coli]]. 
*   **Intrinsically Resistant:** Gram-positive bacteria, anaerobes, and certain gram-negative organisms like *Proteus*, *Serratia*, *Providencia*, and *[[Burkholderia]]*.

#### Pharmacokinetics
| Parameter | Description |
| :--- | :--- |
| **Absorption** | Not absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]]; must be administered via parenteral routes for systemic effect, or topically. |
| **Distribution** | Poor penetration into the [[cerebrospinal fluid]] (CSF), biliary tract, and joint spaces. Highly bound to tissues. |
| **Metabolism & Excretion** | Excreted primarily via the kidneys. Requires strict dose adjustment in renal impairment to avoid severe toxicity. |
| **Formulation Differences** | Polymyxin B is administered in its active form systemically. Colistin is administered as an inactive prodrug, colistimethate sodium (CMS), which is converted to the active drug in the body. |

#### Clinical Indications
Because of their high toxicity profile, systemic polymyxins are reserved strictly for severe infections where safer antibiotics have failed.

1. **Systemic Infections (Salvage Therapy):** Used intravenously for life-threatening multidrug-resistant infections (e.g., bacteremia, ventilator-associated pneumonia, meningitis) caused by *Pseudomonas aeruginosa* or carbapenem-resistant *Acinetobacter baumannii*.
    *   *Note:* Polymyxin B is generally preferred for bloodstream infections and [[pneumonia]], whereas colistimethate sodium is preferred for [[Treatment of Urinary Tract Infections|urinary tract infections]] because it concentrates well in the urine.
2. **Topical Use:** Frequently formulated with [[bacitracin]] or [[neomycin]] for superficial skin infections, [[conjunctivitis]], and [[otitis externa]].
3. **Bladder Irrigation:** Combined with neomycin as a continuous bladder irrigation to prevent bacteriuria and bacteremia in patients with short-term indwelling catheters.

#### Adverse Effects
The clinical utility of Polymyxin B is severely restricted by its dose-dependent toxicities.
*   **Nephrotoxicity:** The most common and dose-limiting adverse effect. It manifests as [[acute kidney injury]] (proteinuria, hematuria, nitrogen retention). It is generally reversible upon discontinuation but requires vigilant monitoring of serum creatinine.
*   **Neurotoxicity:** Manifests as dizziness, slurred speech, paresthesias (numbness and tingling of the extremities and face), vertigo, and muscle weakness.
*   **Neuromuscular Blockade:** Can cause potentially fatal respiratory paralysis, particularly in patients with [[Acute renal failure|renal failure]] or those concurrently receiving neuromuscular blocking agents or [[aminoglycosides]].

#### Mnemonic for Polymyxin B
**"POLY-B"**
*   **P** - **Pseudomonas** & **Pathogens** (specifically Gram-negative MDR strains)
*   **O** - **Ointment/Otic/Ophthalmic** formulations (very common as topical agents)
*   **L** - **Lipopolysaccharide** (LPS) target in the outer membrane
*   **Y** - **Yikes!** Toxicities are high (Salvage therapy only)
*   **B** - **Blockade** (Neuromuscular) & **Bactericidal**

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
