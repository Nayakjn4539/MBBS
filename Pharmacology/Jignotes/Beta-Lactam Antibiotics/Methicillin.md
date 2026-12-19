---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 941
---

# Methicillin

**Methicillin** is a semisynthetic, narrow-spectrum beta-lactam antibiotic belonging to the class of **penicillinase-resistant penicillins** (also known as antistaphylococcal penicillins). While historically significant, its role in modern medicine is heavily restricted due to specific toxicities.

#### Classification and Chemistry
*   **Class:** Beta-lactam antibiotics $\rightarrow$ [[Penicillins]] $\rightarrow$ Penicillinase-resistant penicillins.
*   **Structurally designed:** Modified to feature a bulky side chain that sterically hinders and prevents its degradation by beta-lactamase (specifically penicillinase) produced by certain bacteria.

#### Mechanism of Action
Like all beta-lactam antibiotics, methicillin exerts a **bactericidal** effect by targeting the bacterial cell wall:
1.  Binds to specific penicillin-binding proteins (**PBPs**) located inside the bacterial cell wall.
2.  Inhibits the final transpeptidation step of peptidoglycan synthesis.
3.  Causes activation of autolytic enzymes (autolysins), leading to bacterial cell lysis and death.

> [!warning] Diagram Alert
> Flowchart showing the mechanism of action of beta-lactam antibiotics binding to PBPs and disrupting peptidoglycan cross-linking leading to cell lysis

#### Antimicrobial Spectrum
The spectrum of activity for methicillin is narrow and strictly targeted toward specific gram-positive cocci:
*   **Highly Active Against:**
    *   Penicillinase-producing staphylococci
    *   Methicillin-susceptible Staphylococcus aureus (**[[Staphylococcal infections|MSSA]]**)
    *   *Staphylococcus epidermidis*
*   **Ineffective Against:**
    *   Methicillin-resistant Staphylococcus aureus (**MRSA**)
    *   Gram-negative bacteria
    *   Enterococci

#### Current Clinical Status & Laboratory Use
*   **Therapeutic Discontinuation:** Methicillin is **no longer used clinically** in the United States (and most of the world) for patient treatment. Its use was abandoned primarily due to its high profile of renal toxicity. 
*   **Diagnostic / Laboratory Role:** Today, methicillin is exclusively utilized in microbiology laboratories in *in vitro* susceptibility testing to identify resistant strains of *[[Staphylococcus aureus]]*. 
    *   Isolates that are susceptible are classified as **MSSA**.
    *   Isolates that resist the drug are classified as **MRSA** (which implies resistance to almost all other beta-lactam antibiotics due to an altered PBP target, typically PBP2a).

#### Pharmacokinetics & Administration
*(Note: Relevant for historical context or laboratory comparison)*
*   **Route:** Parenteral only (Intravenous or Intramuscular). It is not acid-stable and therefore cannot be administered orally.
*   **Elimination:** Primarily via renal excretion.

#### Adverse Effects and Toxicity
*   **[[Glomerulonephritis#Interstitial Nephritis|Interstitial Nephritis]]:** This is the hallmark, severe adverse effect unique to methicillin compared to other penicillins. It causes inflammation of the kidney interstitium, presenting with fever, rash, eosinophilia, and hematuria. This specific, high-risk toxicity is the primary reason the drug was withdrawn from clinical use.
*   **[[Hypersensitivity#Hypersensitivity Reactions|Hypersensitivity reactions]]:** Like all penicillins, it can cause allergic reactions ranging from maculopapular rashes to life-threatening [[anaphylaxis]].

#### Comparison with Other Antistaphylococcal Penicillins
Because of methicillin's toxicity, other drugs in its class are now used clinically for MSSA infections:

| Drug | Route of Administration | Major Clinical Note / Toxicity |
| :--- | :--- | :--- |
| **Methicillin** | I.V., I.M. | **Obsolete clinically**; high risk of interstitial nephritis; used in lab testing. |
| **Nafcillin** | I.V., I.M. | Biliary excretion (safe in renal failure); can cause neutropenia and phlebitis. |
| **Oxacillin** | I.V., I.M., Oral | Hepatic elimination; risk of hepatotoxicity. |
| **[[Dicloxacillin]]** | Oral, I.M., I.V. | Excellent oral absorption for mild-moderate skin/soft tissue infections. |

***

**💡 Mnemonic for Penicillinase-Resistant Penicillins:**
**"CONDM"** 
*   **C**loxacillin
*   **O**xacillin
*   **N**afcillin
*   **D**icloxacillin
*   **M**ethicillin 
*(These act like a "condom" to protect the beta-lactam ring from being destroyed by the "pregnancy" of penicillinase!)*

**💡 Mnemonic for Methicillin Toxicity:**
**M**ethicillin = **M**esses up the **M**acula densa (Kidneys) $\rightarrow$ **Interstitial Nephritis**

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
