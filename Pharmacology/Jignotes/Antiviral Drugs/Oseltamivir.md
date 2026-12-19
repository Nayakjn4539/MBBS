---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1097
---

# Oseltamivir

Oseltamivir is an orally administered, broad-spectrum antiviral drug belonging to the class of neuraminidase inhibitors. It is utilized primarily for the treatment and prophylaxis of [[Influenza\|Influenza A]] and Influenza B viral infections. 

#### Mechanism of Action
*   **Prodrug Conversion:** Oseltamivir is an ester prodrug that is rapidly hydrolyzed in the intestine and by liver esterases into its active form, oseltamivir carboxylate.
*   **Enzyme Inhibition:** It functions as a sialic acid analogue that competitively binds to and inhibits the viral neuraminidase enzyme. 
*   **Prevention of Viral Spread:** Normally, neuraminidase cleaves sialic acid residues to release newly formed virions from the host cell. By inhibiting this enzyme, oseltamivir carboxylate prevents the release of progeny virions from the infected cell, checking the spread of the virus within the host.

> [!warning] Diagram Alert
> mechanism of action of oseltamivir blocking the neuraminidase enzyme on the surface of an influenza virus attached to a host cell

#### Clinical Indications and Spectrum
*   **Viral Spectrum:** Highly effective against Influenza A (including H1N1/swine flu and H5N1/bird flu strains) and Influenza B.
*   **Treatment:** Decreases the severity, duration, and complications of influenza illness. It *must* be initiated early, ideally within 48 hours of symptom onset, because viral replication peaks during the first 2 days.
*   **Prophylaxis:** Prevents illness in close contacts of influenza patients when administered within 2 days of exposure.

#### Pharmacokinetics

| Parameter | Characteristic |
| :--- | :--- |
| **Absorption** | Orally active with high bioavailability (~80%). Food has a negligible effect on the Area Under Curve (AUC) but reduces gastric irritation. |
| **Metabolism** | Rapidly and nearly completely hydrolyzed by liver esterases to the active metabolite. The active metabolite undergoes negligible further metabolism (<10%). |
| **Protein Binding** | Very low (~3% for the active metabolite). |
| **Half-life (t1/2)** | 6 to 10 hours for oseltamivir carboxylate. |
| **Excretion** | Primarily excreted unchanged (95%) via the kidneys. |

#### Dosage and Administration
*   **Therapeutic Dose:** 75 mg orally twice daily (BD) for 5 days.
*   **Prophylactic Dose:** 75 mg orally once daily (OD) for 7-10 days.
*   **Dose Adjustments:** Required in patients with renal insufficiency (specifically when creatinine clearance is â‰¤ 50 mL/min). 
*   **Pediatric Note:** It may lack efficacy in very young infants if they fail to efficiently generate the active metabolite from the prodrug.
*   **Common Trade Names:** TAMIFLU, ANTIFLU, FLUVIR.

#### Adverse Effects
Oseltamivir is generally well tolerated, but it can present with the following side effects:
*   **Gastrointestinal:** Nausea, vomiting, and abdominal pain due to gastric irritation. *Clinical tip: Taking the drug with food significantly reduces these symptoms.*
*   **Central Nervous System (CNS):** Headache, weakness, sadness, insomnia, and dizziness.
*   **Respiratory:** Cough.
*   **Dermatological:** Occasional skin reactions and rashes.

#### Resistance
*   Resistance develops primarily through point mutations in the viral neuraminidase enzyme gene. 
*   While H1N1 strains mostly remain sensitive, localized resistance in seasonal Influenza A and H5N1 has been encountered. 
*   Some oseltamivir-resistant strains may still remain susceptible to the inhaled neuraminidase inhibitor, [[zanamivir]]. 
*   Mutant strains resistant to oseltamivir are often less infective and less virulent than wild-type strains.

#### Mnemonic for Oseltamivir
**TAMIFLU**
*   **T** - **T**reats Influenza A & B
*   **A** - **A**dminister early (within 48 hours of symptom onset)
*   **M** - **M**utated neuraminidase causes resistance
*   **I** - **I**nfluenza release blocked (inhibits virion budding)
*   **F** - **F**ood reduces GI side effects (nausea/vomiting)
*   **L** - **L**iver esterases activate the prodrug
*   **U** - **U**rine excretion (needs renal dose adjustment)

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
