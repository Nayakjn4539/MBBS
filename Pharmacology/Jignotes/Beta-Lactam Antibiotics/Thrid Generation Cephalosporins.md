---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 960
---

# Thrid Generation Cephalosporins

### Third Generation Cephalosporins

**Third-generation cephalosporins** belong to the beta-lactam antibiotics class and are characterized by an expanded spectrum of activity against Gram-negative bacteria, enhanced resistance to bacterial beta-lactamases, and the ability of several parenteral agents to cross the Blood-Brain Barrier (BBB) to achieve therapeutic concentrations in the [[cerebrospinal fluid]] (CSF).

#### Classification & Examples

The third-generation cephalosporins can be broadly classified based on their route of administration:

*   **Parenteral (IV/IM) Agents:**
    *   [[Antibacterials that Inhibit Cell Wall Synthesis|Ceftriaxone]] 
    *   Cefotaxime
    *   Ceftazidime
    *   Cefoperazone
*   **Oral Agents:**
    *   Cefixime
    *   Cefpodoxime proxetil
    *   Cefdinir
    *   Ceftibuten
    *   Cefditoren

> [!warning] Diagram Alert
> Flowchart showing the classification of cephalosporins from first to fifth generation, highlighting the expanded gram-negative spectrum and CSF penetrability of the third generation

#### Mechanism of Action
Like all beta-lactam antibiotics, third-generation cephalosporins are **bactericidal**. 
1. They bind covalently to specific penicillin-binding proteins (PBPs) located inside the bacterial cell wall.
2. This binding inhibits the transpeptidation reaction necessary for cross-linking the peptidoglycan chains.
3. The disruption of cell wall synthesis leads to activation of autolysins and ultimately causes bacterial cell lysis and death.

#### Antimicrobial Spectrum
*   **Highly Active Against Gram-Negative Bacilli:** Excellent activity against members of the *Enterobacteriaceae* family (e.g., *E. coli*, *Klebsiella*, *Proteus*, *Salmonella*, *Shigella*).
*   **Gram-Negative Cocci:** Highly potent against [[Neisseria gonorrhoeae]] and [[Neisseria meningitidis]].
*   **Gram-Positive Coverage:** Slightly less active against Gram-positive cocci (like *Staphylococcus aureus*) compared to first-generation agents, but maintain excellent efficacy against Streptococcus pneumoniae (including penicillin-resistant strains) and *Streptococcus pyogenes*.
*   **Anti-Pseudomonal Activity:** Ceftazidime and Cefoperazone have specialized, highly potent activity against [[Pseudomonas aeruginosa]]. Other third-generation agents lack reliable anti-pseudomonal coverage.

#### Pharmacokinetics
| Pharmacokinetic Parameter | Characteristics & Key Exceptions |
| :--- | :--- |
| **Absorption** | Oral agents (Cefixime, Cefdinir) are well absorbed from the GI tract. Parenteral agents must be administered IV or IM. |
| **Distribution** | Widely distributed in body tissues. **Parenteral agents** (Ceftriaxone, Cefotaxime, Ceftazidime) achieve excellent levels in the CSF when meninges are inflamed. *Oral third-generation agents achieve low CSF levels and are NOT used for meningitis.* |
| **Metabolism** | Most undergo minimal hepatic metabolism. Cefotaxime is deacetylated to a less active metabolite. |
| **Excretion** | Primarily excreted unchanged via the kidney (requires dose adjustment in [[Acute renal failure\|renal failure]]). **Exceptions:** Ceftriaxone and Cefoperazone are excreted predominantly in the [[bile]] (no renal dose adjustment needed). |
| **Half-Life (t1/2)** | Varies by drug. Ceftriaxone has an unusually long half-life (~8 hours), allowing for **once-daily dosing**. |

#### Therapeutic Uses
Third-generation cephalosporins are considered the drugs of choice for several severe and life-threatening infections:

1.  **Bacterial Meningitis:** 
    *   Ceftriaxone or Cefotaxime are the first-line empirical treatments for community-acquired meningitis (often combined with [[vancomycin]] and/or [[ampicillin]] to cover resistant *Pneumococci* and *Listeria*).
    *   Ceftazidime is specifically used for *Pseudomonas* meningitis.
2.  **[[Typhoid Fever]] (Enteric Fever):**
    *   Ceftriaxone or Cefoperazone are currently the fastest acting and most reliable drugs for empirical therapy of typhoid, especially in areas with fluoroquinolone or chloramphenicol resistance.
3.  **[[Gonorrhea]] & [[Chancroid]]:** 
    *   A single IM dose of Ceftriaxone is the drug of choice for uncomplicated gonococcal infections (often co-administered with [[Azithromycin]] for presumed chlamydia co-infection). 
4.  **Severe [[Nosocomial Infections]]:** 
    *   Used for hospital-acquired pneumonia, [[Sepsis|septicemia]], and complicated intra-abdominal infections (often in combination with an aminoglycoside). 
5.  **[[Pseudomonas Infections]]:** 
    *   Ceftazidime or Cefoperazone combined with an aminoglycoside (e.g., [[Gentamicin]]) are used for severe pseudomonal infections.

#### Adverse Effects
Third-generation cephalosporins are generally well tolerated, but can cause:
*   **Hypersensitivity Reactions:** Maculopapular rash, fever, [[urticaria]], and rarely [[anaphylaxis]]. Cross-reactivity with penicillins is low but possible (1-10%).
*   **Gastrointestinal Upset:** Diarrhea is common. Can disrupt normal gut flora leading to [[Clostridium difficile]]-associated [[pseudomembranous colitis]].
*   **Biliary Sludging (Pseudolithiasis):** Specifically seen with Ceftriaxone due to its high biliary excretion; can cause symptomatic gallstones, particularly in children.
*   **Bleeding Disorders & Hypoprothrombinemia:** Cephalosporins containing a **methylthiotetrazole (MTT) side chain** (like Cefoperazone) can cause bleeding by inhibiting Vitamin K-dependent clotting factor synthesis. This is treated/prevented with [[Vitamin K]].
*   **Disulfiram-like Reaction:** Concomitant ingestion of alcohol with MTT side-chain cephalosporins (Cefoperazone) can lead to flushing, nausea, and hypotension due to aldehyde dehydrogenase inhibition.

#### 🧠 Quick Mnemonics
**"Taz the Operator fights Pseudomonas"**
*   Cef**TAZ**idime and Cef**OPER**azone are the 3rd generation agents active against *Pseudomonas aeruginosa*.

**"Triax and Oper take the Biliary Train"**
*   Cef**TRIAX**one and Cef**OPER**azone are excreted via **bile** (no dose adjustment needed in renal failure).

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
