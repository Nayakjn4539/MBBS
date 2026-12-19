---
status: pending
tags: []
subject: Pharmacology
topic: Macrolide And Others
up: 1003
---

# Mupirocin

Mupirocin is a topical antibacterial agent originally obtained from a species of [[Pseudomonas Aeruginosa|Pseudomonas]]. It has a unique chemical structure and mechanism of action, making it distinct from other classes of antibiotics. 

#### Mechanism of Action
*   **Target Enzyme:** Mupirocin exerts its antibacterial effect by reversibly binding to and inhibiting the enzyme isoleucyl tRNA synthase. 
*   **Protein Synthesis Inhibition:** By blocking this enzyme, it halts the production of isoleucyl-tRNA, causing a depletion of factors required for bacterial protein synthesis. 
*   **Action Type:** It acts as a bacteriostatic agent at lower concentrations but becomes a bactericidal agent at the high concentrations achieved with local topical application.

> [!warning] Diagram Alert
> flowchart showing mupirocin entering the bacterial cell, binding to isoleucyl tRNA synthase, blocking isoleucine incorporation, and halting protein synthesis

#### Antibacterial Spectrum
It is highly effective primarily against gram-positive bacteria, which include:
*   [[Staphylococcus aureus]] (both methicillin-susceptible Staphylococcus aureus / [[Staphylococcal infections|MSSA]] and methicillin-resistant Staphylococcus aureus / MRSA).
*   [[Streptococcus pyogenes]] (both penicillin-sensitive and penicillin-resistant strains).

#### Resistance Mechanisms
Because of its unique mechanism, there is **no cross-resistance** between mupirocin and other classes of antibiotics. When resistance does occur, it happens via two main pathways:
1.  **Low-Level Resistance:** Results from chromosomal point mutations in the target synthetase enzyme gene.
2.  **High-Level Resistance:** Mediated by an acquired plasmid that encodes a novel "bypass" isoleucyl tRNA synthase which has very poor binding affinity for mupirocin.

#### Clinical Indications and Uses
Mupirocin is formulated strictly for topical use (usually as a 2% ointment) because it is rapidly broken down and inactivated if administered systemically. 

| Indication Category | Specific Uses |
| :--- | :--- |
| **Dermatological Infections** | Used topically applied 3 times daily for superficial skin infections including [[impetigo]], [[furunculosis]], [[folliculitis]], infected insect bites, and small wounds. |
| **Nasal Decolonization** | Intranasal application is the drug of choice for the eradication of staphylococcal nasal carrier states, especially in healthcare workers or patients colonized with MRSA. |

#### Adverse Effects
Given its strictly topical route, systemic toxicity is not a concern. The adverse effects are localized to the site of application and are generally mild:
*   Local itching (pruritus).
*   Local irritation or burning sensation.
*   Erythema (local redness).

#### Mnemonic for Mupirocin
Remember the key facts with **MUPIR**:
*   **M** - MRSA and MSSA eradication (nasal carriers)
*   **U** - **U**sed topically only (2% ointment)
*   **P** - Protein synthesis inhibition
*   **I** - Isoleucyl tRNA synthase is the target
*   **R** - **R**esistance is plasmid-mediated (high level)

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
