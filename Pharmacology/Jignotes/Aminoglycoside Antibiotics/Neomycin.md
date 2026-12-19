---
status: pending
tags: []
subject: Pharmacology
topic: Aminoglycoside Antibiotics
up: 982
---

# Neomycin

### Neomycin: Pharmacological Profile

Neomycin is a wide-spectrum aminoglycoside antibiotic derived from the actinomycete *Streptomyces fradiae*. Due to its severe toxicity profile, its use is strictly limited to topical and specific oral indications rather than systemic administration.

#### Antimicrobial Spectrum
*   **Sensitive Organisms:** Highly active against most [[Bacterial Classification#Gram-Negative Bacilli|gram-negative bacilli]] and select gram-positive cocci.
*   **Resistant Organisms:** It is notable that *[[Pseudomonas aeruginosa]]* and *[[Streptococcus pyogenes]]* are inherently resistant to Neomycin.

#### Pharmacokinetics
*   **Absorption:** Because of its highly polar, polycationic chemical structure, Neomycin exhibits minimal gastrointestinal absorption. Approximately 97% of an orally administered dose remains unabsorbed and is excreted unchanged in the feces.
*   **Distribution & Excretion:** The minute fraction (about 3%) that is absorbed systemically is rapidly excreted by the [[kidney]].
*   **Systemic Toxicity Barrier:** It is **never** administered via the parenteral route (intravenous or intramuscular) because it concentrates heavily in the renal cortex and inner ear, making it the most nephrotoxic of all [[aminoglycosides]].

> [!warning] Diagram Alert
> flowchart showing the mechanism of neomycin in hepatic encephalopathy by reducing ammonia producing intestinal flora

#### Clinical Uses and Routes of Administration
Because systemic administration is contraindicated, Neomycin is utilized via localized routes:

| Route of Administration | Clinical Indications | Pharmacological Rationale & Dosing |
| :--- | :--- | :--- |
| **Topical** | Skin infections, [[burns]], ulcers, wounds, and ocular infections/otic infections. | Formulated as 0.3–0.5% skin ointments, creams, or eye drops. Often combined with other antibiotics like [[bacitracin]], [[polymyxin B]], and gramicidin (e.g., Neosporin) to broaden the spectrum. |
| **Oral** | **Preoperative gut sterilization** prior to colorectal surgery. | Given as 1 g orally 3-4 times a day for 1-2 days (often alongside 1 g [[erythromycin]]) to suppress normal intestinal flora and reduce post-operative infection risks. |
| **Oral** | **Hepatic encephalopathy** (Hepatic coma). | Suppresses colonic bacteria responsible for converting proteins into [[ammonia]] ($NH_3$). Reducing blood $NH_3$ levels helps reverse encephalopathy. *(Note: [[Lactulose]] is now the preferred first-line agent for this condition)*. |
| **Irrigation** | **Bladder irrigation**. | Used as a continuous irrigation solution (combined with polymyxin B) through indwelling catheters to prevent bacteriuria and bacteremia. |

#### Adverse Effects and Toxicity
*   **Nephrotoxicity:** If absorbed systemically, Neomycin is exceptionally nephrotoxic. It damages the proximal tubular cells, leading to renal impairment. 
*   **[[Ototoxicity]]:** It causes profound and irreversible auditory toxicity by destroying the outer hair cells in the [[cochlea]]. It has the maximum auditory toxicity among all aminoglycosides.
*   **Gastrointestinal Effects:** Prolonged oral use causes morphological abnormalities in the [[intestinal mucosa]]. This structural damage presents clinically as steatorrhoea and a [[malabsorption syndrome]].
*   **Neuromuscular blockade:** Like other aminoglycosides, systemic absorption (e.g., if erroneously used as a peritoneal wash during surgery) can potentiate neuromuscular blocking agents and cause severe respiratory paralysis. 

#### Mnemonic for Neomycin
To remember the unique characteristics of Neomycin, remember **NEO-MYCIN**:
*   **N**ephrotoxic (Most nephrotoxic aminoglycoside)
*   **E**ncephalopathy (Used orally for Hepatic Encephalopathy)
*   **O**totoxic (Maximal auditory damage)
*   **M**alabsorption & Mucosal damage (Steatorrhea with oral use)
*   **Y**ucky for *Streptococcus pyogenes* & *Pseudomonas* (Resistant)
*   **C**olorectal surgery (Used for gut sterilization)
*   **I**ntravenous route is strictly contraindicated
*   **N**eosporin component (Used topically)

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
