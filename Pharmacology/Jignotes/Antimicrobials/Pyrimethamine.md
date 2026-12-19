---
status: pending
tags: []
subject: Pharmacology
topic: Antimicrobials
up: 909
---
# Pyrimethamine

#### Overview & Classification
Pyrimethamine is a highly effective antiprotozoal drug and antimicrobial agent that is primarily classified as an antifolate. It is widely utilized in the management and prophylaxis of specific parasitic infections, notably [[malaria]] and [[toxoplasmosis]]. 

#### Mechanism of Action
Pyrimethamine acts by interfering with the folate metabolism of the invading parasite:
*   It specifically targets and inhibits the enzyme dihydrofolate reductase.
*   This inhibition blocks the conversion of dihydrofolate to the active tetrahydrofolate.
*   Consequently, it prevents the synthesis of [[Folic Acid|folic acid]], which is a crucial precursor for the parasite's nucleotide synthesis and metabolic pool.
*   Without nucleotides, the synthesis of new proteins and [[DNA]] halts, preventing parasite replication. 

> [!warning] Diagram Alert
> Flowchart illustrating the folic acid synthesis pathway in parasites and the exact site of inhibition by pyrimethamine at the dihydrofolate reductase step

#### Pharmacokinetics
The pharmacokinetic profile of pyrimethamine allows for infrequent dosing but requires attention to its accumulation in the body:
*   **Absorption:** It is completely absorbed from the gastrointestinal tract after oral administration.
*   **Distribution:** The drug is highly bound to [[plasma proteins]] and distributes widely, accumulating significantly in the liver, [[kidney]], [[Anantomical development of lungs|lungs]], and [[spleen]].
*   **Half-life:** It possesses an exceptionally long plasma half-life ranging from 80 to 90 hours.
*   **Excretion:** Because of its prolonged presence in the body, it is excreted very slowly in the urine.

#### Clinical Uses
Pyrimethamine is rarely used as a monotherapy due to the risk of resistance; it is almost always administered as a [[Palonosetron#Combination Therapy|combination therapy]].

| Clinical Condition | Preferred Drug Combinations & Rationale |
| :--- | :--- |
| **Malaria** | Used as an erythrocytic schizonticide (blood stages) and for [[Influenza#Chemoprophylaxis\|chemoprophylaxis]]. It is classically combined with [[sulfadoxine]] to form sulfadoxine-pyrimethamine. In modern regimens for uncomplicated Plasmodium falciparum malaria, it is also used alongside [[artesunate]] as part of artemisinin-based combination therapy. |
| **Toxoplasmosis** | The treatment of choice for toxoplasmosis is the combination of pyrimethamine and [[sulfadiazine]]. Alternatively, in patients who cannot tolerate sulfonamides, it can be combined with [[clindamycin]]. |

#### Adverse Effects
Because it targets folate pathways, the adverse effects of pyrimethamine often mirror states of folate deficiency and hypersensitivity:
1.  **Hematological:** Megaloblastic anaemia due to the inhibition of human folate metabolism at high doses.
2.  **Dermatological:** Skin rashes and [[urticaria]].
3.  **Pregnancy considerations:** It has a documented teratogenic effect, meaning its use requires careful risk-benefit analysis (and frequently folate supplementation) if considered during pregnancy.

---

#### ðŸ’¡ Mnemonic: **PYRAMID**
Use this to remember the high-yield exam facts about Pyrimethamine:

*   **P** - **P**rolonged plasma half-life (80-90 hours) & highly bound to **P**lasma proteins
*   **Y** - **Y**ikes! Teratogenic (causes teratogenic effect)
*   **R** - **R**ashes & Urticaria
*   **A** - **A**ntifolate drug
*   **M** - **M**egaloblastic anaemia / **M**alaria treatment
*   **I** - **I**n combination with sulfadiazine for Toxoplasmosis
*   **D** - **D**ihydrofolate reductase inhibitor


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
