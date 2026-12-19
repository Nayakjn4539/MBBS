---
status: pending
tags: []
subject: Pharmacology
topic: Sulfonamides, Cotrimoxazole And Quinolone
up: 935
---
# Pazufloxacin

**Pazufloxacin** is a broad-spectrum fluoroquinolone antibiotic utilized primarily for severe and resistant bacterial infections. It acts by inhibiting key bacterial enzymes required for DNA replication and transcription.

#### Mechanism of Action
*   **Dual Target Inhibition:** Pazufloxacin inhibits both bacterial DNA gyrase and topoisomerase IV.
*   **Significance:** This dual mechanism confers robust activity against both gram-negative and gram-positive bacteria and results in a uniquely **low potential to select resistant mutants**.

> [!warning] Diagram Alert
> Flowchart illustrating the dual inhibition of DNA gyrase and topoisomerase IV by pazufloxacin and subsequent prevention of bacterial DNA replication

#### Antimicrobial Spectrum
Pazufloxacin exhibits potent activity against a wide variety of pathogens:
*   **Highly Susceptible:** Most species of Enterobacteriaceae.
*   **Good Activity Against Resistant Strains:**
    *   Resistant *[[Pseudomonas Aeruginosa|Pseudomonas]]*.
    *   [[Staphylococcal infections|MRSA]] (Methicillin-resistant *Staphylococcus aureus*).
    *   Ampicillin-resistant *[[Haemophilus influenzae]]*.
    *   *Klebsiella pneumoniae*.

#### Pharmacokinetics (PK)
*   **Distribution:** After intravenous infusion, it extensively penetrates most body fluids, including the [[cerebrospinal fluid]] (CSF).
*   **Excretion:** It is primarily excreted unchanged in the urine.
*   **Half-life (t½):** 1.5 to 2 hours.

#### Clinical Indications
Pazufloxacin is indicated for a variety of severe and hospital-acquired infections:
*   **Respiratory Tract:** [[Pneumonia]], lung abscesses.
*   **Genitourinary Tract:** Upper and lower [[Treatment of Urinary Tract Infections|urinary tract infections]] (UTI), endometritis.
*   **Abdominal:** [[Peritonitis]], intraabdominal abscesses.
*   **Skin and Soft Tissue:** Secondary infections following [[burns]] and traumatic injuries.
*   **General:** Empirical therapy for [[nosocomial infections]].

> **Mnemonic for Pazufloxacin Indications: PULSE**
> *   **P**neumonia / Peritonitis
> *   **U**rinary tract infections (upper & lower)
> *   **L**ung abscesses
> *   **S**kin infections (burns/injuries)
> *   **E**ndometritis / Empirical therapy for nosocomial infections

#### Adverse Effects
While generally effective, its use is restricted due to certain toxicities:
*   **Common:** Nausea, [[diarrhoea]], and cutaneous rashes.
*   **Severe (Dose-limiting):** Rarely causes [[seizures]]. The inherent risk of neurotoxicity and seizures often limits the maximum allowable dosage.

#### Dosage and Administration
| Parameter | Details |
| :--- | :--- |
| **Standard Adult Dose** | 500 mg |
| **Elderly Dose** | 300 mg |
| **Route & Method** | Intravenous (i.v. infusion) over 30–60 minutes |
| **Frequency** | Twice daily |
| **Maximum Duration** | 14 days |
| **Commercial Brands (India)** | PAZACE, PAZFLO, PAZUBID (available as 500 mg/100 ml and 300 mg/100 ml injections) |

#### Clinical Status and Approval
*   The clinical evidence regarding its overall efficacy and safety remains limited.
*   **Not approved** by major regulatory bodies such as the US-FDA (USA) or in the UK.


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
