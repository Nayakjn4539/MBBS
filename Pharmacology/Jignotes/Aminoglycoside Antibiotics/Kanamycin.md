---
status: pending
tags: []
subject: Pharmacology
topic: Aminoglycoside Antibiotics
up: 980
---

# Kanamycin

Kanamycin is a potent bactericidal aminoglycoside antibiotic primarily utilized for the treatment of severe infections caused by aerobic gram-negative bacteria and select mycobacterial infections. 

#### Mechanism of Action
*   **Target:** Like other aminoglycoside antibiotics, Kanamycin acts as a bactericidal inhibitor of bacterial protein synthesis.
*   **Binding:** It binds irreversibly to the 30S ribosomal subunit of the bacterial ribosome.
*   **Effect:** This binding blocks the A-site, causing misreading of mRNA, leading to the formation of abnormal, nonfunctional proteins and ultimate bacterial cell death.

> [!warning] Diagram Alert
> mechanism of aminoglycosides binding to the 30S ribosomal subunit and blocking the mRNA translation process

#### Antimicrobial Spectrum and Clinical Uses
*   **Gram-Negative Coverage:** Highly active against aerobic gram-negative bacteria.
*   **Tuberculosis ([[National Tuberculosis Elimination Program|TB]]):** Classified historically as a parenteral, second-line anti-TB drug for the treatment of multidrug-resistant tuberculosis ([[National Tuberculosis Elimination Program\|MDR-TB]]).
*   **Nontuberculous Mycobacteria (NTM):** Utilized in hard-to-treat NTM infections.
*   **Current Clinical Status:** While once a standard of care for MDR-TB, Kanamycin (along with capreomycin and [[streptomycin]]) has largely been phased out of modern TB treatment regimens due to its significant dose- and duration-dependent toxicities.

#### Pharmacokinetics
| Parameter | Characteristics |
| :--- | :--- |
| **Absorption** | Poor gastrointestinal absorption (<1%); must be administered parenterally (via intravenous injection or intramuscular injection) for systemic infections. |
| **Distribution** | Penetration into the [[cerebrospinal fluid]] ([[Organization Of Nervous System\|CSF]]) is characteristically poor. |
| **Metabolism & Excretion** | Eliminated unchanged almost entirely through renal elimination. Requires strict dose adjustment and therapeutic monitoring in patients with renal impairment. |

#### Adverse Effects and Toxicities
The therapeutic use of Kanamycin is strictly limited by its narrow therapeutic index and severe adverse effect profile:
*   **[[Ototoxicity]]:** Causes dose- and duration-dependent damage to the inner ear, presenting as irreversible [[hearing loss]] (cochlear damage) and vestibular damage.
*   **Nephrotoxicity:** Causes damage to the renal tubules, which is generally reversible but requires close therapeutic drug monitoring.
*   **Neuromuscular Blockade:** Can induce or exacerbate muscle weakness, which is particularly dangerous in conditions like [[myasthenia gravis]].

#### Pharmacological Derivatives
*   **[[Amikacin]]:** Amikacin is a semisynthetic derivative of Kanamycin.
*   **Advantage over Kanamycin:** Amikacin was developed to resist degradation by aminoglycoside-modifying enzymes, giving it a broader spectrum of activity against organisms that have developed resistance to Kanamycin and other earlier [[aminoglycosides]]. It closely resembles Kanamycin in terms of its pharmacokinetics, dosing, and toxicity profiles.

#### Mnemonic
To remember the core toxicities associated with Kanamycin and other aminoglycosides, remember **NNO**:
*   **N** - **Nephrotoxicity**
*   **N** - **Neuromuscular blockade**
*   **O** - **Ototoxicity** (irreversible)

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
