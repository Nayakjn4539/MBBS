---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1149
---

# Raltegravir

### Raltegravir (RAL)

Raltegravir is an antiretroviral agent belonging to the class of integrase strand transfer inhibitors (INSTIs). It is a crucial component of antiretroviral therapy (ART) regimens used to suppress [[Hepatitis B#Viral Replication|viral replication]] in patients with [[HIV  AIDS|HIV infection]].

#### Mechanism of Action
* **Target Enzyme:** Raltegravir selectively binds to the HIV-encoded integrase enzyme, which is essential for viral replication in both HIV-1 and HIV-2 viruses.
* **Action:** It blocks the catalytic activity of integrase, thereby preventing the integration of HIV DNA (the provirus) into the chromosomes of the host cells. 

> [!warning] Diagram Alert
> diagram illustrating the life cycle of HIV with focus on the nucleus where raltegravir blocks the integrase enzyme from inserting viral DNA into the host genome

#### Pharmacokinetics (ADME)
* **Absorption:** Peak plasma concentrations occur approximately 1 hour after oral administration. It can be administered without regard to food, although high-fat meals can increase the area under the curve (AUC) by up to 2-fold, and low-fat meals may modestly decrease it.
* **Distribution:** It is approximately 83% bound to [[plasma proteins]].
* **Metabolism:** Unlike many other antiretroviral drugs, raltegravir is not metabolized by the cytochrome P450 system. Instead, it undergoes glucuronidation primarily mediated by the UGT1A1 enzyme (with minor contributions from UGT1A3 and UGT1A9). 
* **Elimination:** It exhibits biphasic elimination. The initial $\alpha$ phase half-life is about 1 hour (which accounts for a large portion of the AUC), while the terminal $\beta$ phase half-life is approximately 12 hours. 

#### Clinical Uses & Dosing
* **Spectrum:** Potent antiviral activity against both HIV-1 and HIV-2.
* **Indications:** Approved for the treatment of HIV infection in adults and children weighing $\ge$ 2 kg. It is also utilized as a preferred third drug alternative in [[Measles containing vaccine#Post-Exposure Prophylaxis|post-exposure prophylaxis]] (PEP) regimens for 4 weeks.
* **Dosage Forms:** 
  * 400 mg twice-daily oral formulation.
  * 1200 mg once-daily oral formulation (restricted to treatment-naÃ¯ve patients or patients who are already virologically suppressed on the twice-daily formulation).

#### Adverse Effects
Raltegravir is generally well-tolerated, but it can present with specific toxicities:
* **Common:** Nausea, [[Epidemiology & control of acute diarrheal disease|diarrhea]], headache, dizziness, fatigue, and insomnia.
* **Musculoskeletal:** Myopathy, myalgia, and potentially fatal [[rhabdomyolysis]] (associated with elevated [[creatine kinase]]).
* **Dermatological & Hypersensitivity:** Skin rash. Rarely, it can progress to severe hypersensitivity reactions including [[Stevens-Johnson syndrome]], [[Toxic Epidermal Necrolysis]], and DRESS (Drug reaction with eosinophilia and systemic symptoms).
* **Hepatic:** Hepatotoxicity, hepatitis, and hepatic failure.

#### Drug Interactions
* **Polyvalent Cations:** Raltegravir chelates with polyvalent cations such as [[calcium]], [[magnesium]], and aluminum (often found in antacids and laxatives). Administration must be strictly separated from these agents by several hours to prevent significant reductions in drug absorption.
* **Genetic Variations:** Patients with the UGT1A128/28 genotype exhibit modestly elevated AUC levels compared to normal metabolizers, but this typically does not require dose adjustments.

#### Mnemonic for Raltegravir Features
**RALTE**
* **R**habdomyolysis / **R**ash (Stevens-Johnson syndrome)
* **A**ntacids avoid (due to chelation with polyvalent cations)
* **L**iver toxicity
* **T**ransfer strand inhibitor (Integrase inhibitor)
* **E**liminated by UGT1A1 (Glucuronidation, not CYP450)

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
