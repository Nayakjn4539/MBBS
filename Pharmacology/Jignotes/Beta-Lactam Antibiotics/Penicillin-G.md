---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 937
---

# Penicillin-G

### [[Antibacterials that Inhibit Cell Wall Synthesis|Penicillin G]] (Benzylpenicillin)

Penicillin G is a natural, narrow-spectrum beta-lactam antibiotic primarily effective against a specific subset of bacterial organisms. It serves as the prototype for the penicillin class of antimicrobial agents.

#### Mechanism of Action
*   **Target and Action**: Penicillin G acts as a cell wall synthesis inhibitor. It binds to specific penicillin-binding proteins in the bacterial cell wall, disrupting the cross-linking of peptidoglycan and ultimately leading to bacterial cell death (a bactericidal drug).

#### Antimicrobial Spectrum
Penicillin G has a highly specific, narrow [[Halogens as disinfectant#Antimicrobial Spectrum|antimicrobial spectrum]]. 
*   **Susceptible Organisms**: Highly active against many gram-positive bacteria (e.g., [[Streptococcus agalactiae]]), [[Bacterial Classification#Gram-Negative Cocci|gram-negative cocci]], and spirochetes.
*   **Resistant Organisms**: It is natively inactive against most gram-negative pathogens.

#### Pharmacokinetics and Administration
*   **Gastric Acid Lability**: Penicillin G is rapidly inactivated by gastric acid, which cleaves its essential beta-lactam ring.
*   **Route of Administration**: To circumvent degradation in the stomach, it must be administered via the parenteral route (usually intramuscular injection or intravenous infusion). 

> [!warning] Diagram Alert
> Chemical structure of Penicillin G highlighting the beta-lactam ring and indicating the specific sites of cleavage by gastric acid and bacterial beta-lactamase enzymes

#### Therapeutic Uses
Despite the advent of newer antibiotics, Penicillin G remains the [[Drugs for Threadworm#Drug of Choice|drug of choice]] or a highly effective agent for several classic infectious diseases:

| Disease / Condition | Pathogen / Context | Clinical Notes |
| :--- | :--- | :--- |
| **[[Syphilis]]** | *[[Treponema pallidum]]* | A single treatment is curative for primary and secondary syphilis; no antibiotic resistance is reported. Higher doses are used for cardiovascular syphilis and [[neurosyphilis]]. |
| **[[Leptospirosis]]** | *[[Leptospira]]* species | Curative when administered intravenously. |
| **[[Diphtheria]]** | *[[Corynebacterium diphtheriae]]* | Used to prevent the carrier state (always given alongside primary antitoxin therapy). |
| **[[Tetanus]] & [[Clostridium Perfringens#Gas Gangrene\|Gas Gangrene]]** | *Clostridium* species | Possesses adjuvant value to kill the causative organism, supplementing primary antitoxin measures. |
| **Acute Necrotizing Ulcerative Gingivitis (ANUG)** | Mixed spirochetes and fusobacteria | Also known as trench mouth. Often combined with [[metronidazole]] for rapid resolution. |
| **Neonatal Meningitis** | *Streptococcus agalactiae* | Penicillin G effectively treats group B streptococci infections in the spinal fluid of newborns. |
| **Rare Bacterial Infections** | Various | Highly effective for [[anthrax]], [[actinomycosis]], rat bite fever, and infections caused by [[Listeria monocytogenes]] and Pasteurella multocida. |

#### Prophylactic Uses
*   **[[Rheumatic Fever]]**: Long-acting benzathine penicillin is the drug of choice for preventing recurrences of rheumatic fever caused by group A streptococci.

#### Mechanisms of Bacterial Resistance
*   **Enzymatic Degradation**: Bacteria (e.g., resistant strains of *[[Staphylococcus aureus]]*) acquire plasmids to produce beta-lactamase enzymes (specifically penicillinase).
*   These enzymes chemically open the beta-lactam ring, completely destroying the antimicrobial activity of the drug.

#### Adverse Effects and Toxicity
*   **Mild [[Hypersensitivity#Hypersensitivity Reactions|Hypersensitivity Reactions]]**: Itching and a maculopapular rash are the most commonly reported reactions but are not life-threatening.
*   **Severe Allergic Reaction ([[Anaphylaxis]])**: Can provoke severe, life-threatening anaphylactic shock presenting within minutes as generalized [[urticaria]], swelling of the lips/airway, [[Postural Hypotension|hypotension]], and bronchospasm.
    *   *Management*: Immediate administration of adrenaline ([[epinephrine]]) 0.5 mL of a 1:1000 solution via the intramuscular route.
*   **Rechallenge/Desensitization**: A patient with a documented penicillin allergy should generally avoid the drug. However, if the benefits strictly outweigh the risks (e.g., a pregnant patient with syphilis), the patient may be carefully rechallenged using a highly monitored desensitization procedure.

> **Mnemonic for Therapeutic Uses of Penicillin G:**
> **"SLAP T"**
> *   **S**yphilis / Spirochetes
> *   **L**eptospirosis / Listeria monocytogenes
> *   **A**nthrax / Actinomycosis
> *   **P**asteurella multocida / Pneumococci (susceptible strains)
> *   **T**etanus / Trench mouth (ANUG)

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
