---
status: pending
tags: []
subject: Pharmacology
topic: Antitubercular Drugs
up: 1032
---

# Rifapentine

Rifapentine is a macrocyclic antibiotic belonging to the rifamycin class, closely related to [[rifampin]] and rifabutin. It is primarily utilized as a potent antitubercular drug and shares the same mechanism of action and toxicity profile as rifampin, but is distinguished by its significantly longer half-life, allowing for less frequent dosing. 

#### Mechanism of Action
*   **Target:** Rifapentine enters the mycobacterial cell and binds specifically to the beta subunit of DNA-dependent RNA polymerase, which is encoded by the rpoB gene.
*   **Action:** The drug-enzyme complex suppresses chain formation during [[Inhibitors of RNA Synthesis|RNA synthesis]], effectively halting bacterial transcription.
*   **Activity:** It exhibits highly bactericidal and sterilizing activity against both actively dividing and semi-dormant/persistent populations of [[Mycobacterium tuberculosis]].

> [!warning] Diagram Alert
> Mechanism of action of rifamycins showing binding to the beta subunit of DNA-dependent RNA polymerase and subsequent inhibition of mRNA synthesis in a mycobacterial cell

#### Antimicrobial Spectrum & Resistance
*   **Spectrum:** Highly active against Mycobacterium tuberculosis with Minimum Inhibitory Concentrations (MICs) even lower than those of rifampin. 
*   **Resistance:** Resistance predominantly occurs via a single-step mutation in the rpoB gene (commonly at codons 526 and 531). 
*   **Cross-Resistance:** There is complete cross-resistance between rifapentine and other rifamycins (like rifampin).

#### Pharmacokinetics (ADME)
*   **Absorption:** Best absorbed when administered with food. A high-fat meal increases the area under the curve (AUC) by 50%. 
*   **Distribution:** Highly bound to plasma proteins (approximately 97%).
*   **Metabolism:** Rifapentine acts as a strong inducer of cytochrome P450 enzymes (CYP450) and transport proteins (e.g., P-glycoprotein). It also exhibits autoinduction, meaning it induces its own clearance over time.
*   **Excretion:** It has an extended elimination half-life of 13 to 15 hours (compared to 2-5 hours for rifampin).

#### Therapeutic Uses
Rifapentine is heavily utilized to simplify directly observed therapy (DOT) by decreasing the required dosing frequency.
1.  **Latent Tuberculosis Infection (LTBI):** Administered typically as a once-weekly regimen in combination with [[isoniazid]]. 
2.  **Active [[Tuberculosis]]:** 
    *   Specifically indicated for use in the continuation phase of TB treatment (often dosed once or twice weekly as a substitute for daily rifampin).
    *   *Important:* It is **not suitable** for use during the intensive phase of standard TB therapy.
    *   Recent phase III clinical trials demonstrate that combining high-dose rifapentine with [[moxifloxacin]] can successfully shorten the duration of active TB treatment from 6 months to 4 months.

#### Adverse Effects
The adverse effect profile is nearly identical to rifampin:
*   **Discoloration of Body Fluids:** Causes a harmless, red-orange discoloration of urine, feces, saliva, sweat, and tears (which can permanently stain [[contact lenses]]).
*   **Hepatotoxicity:** Can cause cholestasis or drug-induced liver injury; must be monitored closely, especially when combined with other hepatotoxic drugs.
*   **Systemic Reactions:** Flu-like syndrome (fever, chills, myalgias), especially associated with intermittent dosing schedules.
*   **Gastrointestinal and Dermatological:** Nausea, vomiting, and rash.
*   **Hematological (Rare):** Thrombocytopenia, hemolytic anemia.

#### Drug Interactions
Due to its robust induction of microsomal enzymes (CYP3A4 and others), rifapentine significantly reduces the half-life and plasma concentrations of numerous co-administered drugs. Key interactions include:
| Drug Class | Effect of Rifapentine | Management |
| :--- | :--- | :--- |
| **[[Oral Contraceptives]]** | Increased metabolism leading to contraceptive failure | Switch to non-hormonal contraception or high-dose estrogen pills |
| **HIV Protease Inhibitors & NNRTIs** | Decreased therapeutic levels of antiretrovirals | Monitor closely; may require dose adjustments or use of rifabutin instead |
| **Warfarin** | Accelerated clearance; decreased anticoagulant effect | Increase warfarin dose; monitor INR closely |
| **[[Glucocorticoids]], [[Sulfonylureas]], [[Phenytoin]]** | Decreased efficacy of these agents | Monitor clinical effects; adjust dosages upward |

#### Mnemonic for Rifapentine
**PENT**
*   **P**rolonged half-life (13-15 hours)
*   **E**nzyme inducer (CYP450)
*   **N**ot for intensive phase of TB
*   **T**ake with food / **T**ears turn red-orange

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
