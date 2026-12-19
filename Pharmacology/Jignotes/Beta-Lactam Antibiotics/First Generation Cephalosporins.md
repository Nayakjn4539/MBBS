---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 958
---

# First Generation Cephalosporins

First generation cephalosporins are a subclass of Beta-Lactam Antibiotics developed in the 1960s. They are characterized by their high efficacy against gram-positive bacteria but possess a relatively weaker spectrum of activity against gram-negative bacteria. 

#### Antimicrobial Spectrum
These agents exert a bactericidal action by inhibiting bacterial cell wall synthesis. 
*   **Highly Active Against (Gram-positive bacteria):** [[Streptococcus pyogenes]], Streptococcus viridans, Clostridia species, [[Corynebacterium diphtheriae]], and Actinomyces.
*   **Moderately Active Against (Gram-negative bacteria):** [[Neisseria gonorrhoeae]] (Gonococci), [[Neisseria meningitidis]] (Meningococci), [[Haemophilus influenzae]], [[Klebsiella]] species, [[Moraxella catarrhalis]], and [[Escherichia coli]].
*   **Major Limitation:** They are quite susceptible to staphylococcal beta-lactamase. They are ineffective against Methicillin-resistant Staphylococcus aureus ([[Staphylococcal infections|MRSA]]) and [[Pseudomonas aeruginosa]].

*Mnemonic to remember the spectrum:* **"HE MACKS"** 
**H**aemophilus, **E**. coli, **M**oraxella/Meningococci, **A**ctinomyces, **C**lostridia/Corynebacterium, **K**lebsiella, **S**treptococci.

#### Key Drugs in the Class

| Drug Name | Route of Administration | Important Clinical Notes |
| :--- | :--- | :--- |
| **Cefazolin** | Parenteral (Intravenous injection or Intramuscular injection) | The prototype 1st generation agent. Highly preferred for [[Prophylactic Use of Antimicrobials#Surgical Prophylaxis\|surgical prophylaxis]]. |
| **Cephalexin** | Oral | Prototype for oral administration. Highly effective for pharyngitis when given twice daily. |
| **Cefadroxil** | Oral | Similar to cephalexin; effectively treats oral and skin infections. |
| **Cephradine** | Oral / Parenteral | Rapidly absorbed orally; less commonly used than cephalexin. |

> [!warning] Diagram Alert
> Flowchart demonstrating the classification of Cephalosporins into generations based on their expanding gram-negative coverage and route of administration

#### Pharmacokinetics
*   **Absorption:** Oral agents like Cephalexin and Cefadroxil are readily and almost completely absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. 
*   **Distribution:** Cefazolin attains high concentrations in the [[Blood|blood plasma]] and [[bile]]. They distribute well into tissues but do not penetrate the Blood-Brain Barrier adequately to treat meningitis.
*   **Metabolism & Excretion:** 
    *   They are primarily excreted unchanged by the kidneys via [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]] and [[tubular secretion]]. 
    *   Cefazolin has a comparatively longer plasma half-life (approximately 2 hours) due to its slower rate of tubular secretion.
    *   **Drug Interaction:** Probenecid inhibits the renal tubular secretion of cephalosporins, significantly prolonging their half-life. 
    *   *Note:* Dosage must be reduced in patients with renal insufficiency.

#### Clinical Indications & Therapeutic Uses
*   **Surgical Prophylaxis:** Cefazolin is the drug of choice for preventing infections in most surgical procedures, including high-risk surgeries involving surgical prostheses like artificial heart valves and artificial joints.
*   **Respiratory Tract Infections:** Oral agents are effectively used to treat pharyngitis and mild bronchitis.
*   **Skin and Soft Tissue Infections:** Used for minor pyogenic infections caused by susceptible Streptococci and non-beta-lactamase producing Staphylococci.

#### Dosage Guidelines (Focus: Cefazolin)
| Clinical Scenario | Recommended Dosage |
| :--- | :--- |
| **Mild Infections (Adults)** | 0.5 g every 8 hours (i.v. or i.m.) |
| **Severe Infections (Adults)** | 1.0 g every 6 hours (i.v. or i.m.) |
| **Surgical Prophylaxis** | 1.0 g administered 30 minutes prior to surgery |
| **Children** | 25-50 mg/kg/day divided into equal doses |

#### Adverse Effects
*   **[[Hypersensitivity#Hypersensitivity Reactions|Hypersensitivity Reactions]]:** Maculopapular rash, [[urticaria]], drug fever, and rarely [[anaphylaxis]]. Patients with severe immediate-type penicillin allergy have a cross-reactivity risk.
*   **Gastrointestinal Disturbances:** [[Acute Diarrhoeal Diseases|Diarrhea]], nausea, and vomiting (more common with oral agents like Cephalexin).
*   **Local Reactions:** Intramuscular injections of Cefazolin can be mildly painful, and intravenous infusions may occasionally cause phlebitis.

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
