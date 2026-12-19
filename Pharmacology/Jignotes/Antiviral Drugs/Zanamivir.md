---
status: pending
tags: []
subject: Pharmacology
topic: Antiviral Drugs
up: 1098
---

# Zanamivir

Zanamivir is a potent, broad-spectrum antiviral agent classified as a neuraminidase inhibitor used primarily in the prevention and treatment of respiratory viral infections caused by the [[influenza virus]]. 

#### Mechanism of Action
* **Target Enzyme Inhibition:** Zanamivir competitively inhibits the influenza neuraminidase enzyme at very low concentrations (0.2 to 3 ng/mL). 
* **Prevention of Viral Shedding:** Neuraminidase is a viral enzyme responsible for cleaving sialic acid residues on the host cell surface, which allows newly formed virions to detach from the host cell. By inhibiting this enzyme, zanamivir prevents the release and spread of progeny virions from the infected cell, effectively halting viral replication and dissemination within the respiratory tract.

> [!warning] Diagram Alert
> Flowchart showing the mechanism of action of Zanamivir blocking neuraminidase, leading to the clumping of newly formed influenza virions at the host cell membrane and preventing their release

#### Antimicrobial Spectrum
* Highly active against both influenza A and influenza B viruses.
* Effective against strains resistant to adamantanes (such as [[amantadine]] and rimantadine).
* Retains efficacy against several oseltamivir-resistant strains of influenza A, including specific H1N1 and H5N1 variants.

#### Pharmacokinetics (ADME)
Because of its unique formulation and route of administration, the pharmacokinetic profile of zanamivir differs significantly from other oral antivirals like [[oseltamivir]].

| Pharmacokinetic Parameter | Characteristics |
| :--- | :--- |
| **Route of Administration** | Administered exclusively via oral inhalation as a dry powder using a breath-actuated inhaler device or rotacaps. |
| **Absorption / Bioavailability** | Extremely poor oral absorption; overall systemic bioavailability is very low (< 5%). |
| **Distribution** | Approximately 80% of the inhaled dose is deposited in the [[oropharynx]], and about 15% is deposited directly into the [[lower respiratory tract]]. Protein binding is < 10%. |
| **Metabolism** | Negligible hepatic metabolism. |
| **Excretion** | The small fraction that is systemically absorbed is excreted 100% unchanged in the urine via [[Excretion of Drugs#Renal Excretion\|renal excretion]]. |
| **Half-life (t½)** | 2.5 to 5 hours. |
| **Dose Adjustments** | No dose adjustment is required for elderly patients or patients with renal impairment. |

#### Clinical Uses and Dosage
* **Treatment of Influenza:** Administered at a dose of 10 mg (via breath-actuated inhaler) twice daily (BD) for 5 days. Therapy is highly time-sensitive and must be initiated within 48 hours of symptom onset to effectively reduce the severity, duration, and complications of the illness.
* **Prophylaxis:** Used for post-exposure prophylaxis in household contacts at a dose of 10 mg once daily (OD) for 7 to 10 days.
* **Salvage Therapy:** Strongly recommended for patients who harbor oseltamivir-resistant cases or severely immunocompromised patients.

#### Adverse Effects & Contraindications
* **Respiratory Tract Irritation:** The inhaled dry powder formulation can induce bronchospasm and airway irritation. 
* **Absolute Contraindication:** Highly contraindicated in patients with underlying reactive airway diseases, specifically [[bronchial asthma]] and chronic obstructive pulmonary disease (COPD), due to the risk of severe and potentially fatal bronchospasm.
* **Minor Side Effects:** Systemic side effects are rare due to low absorption, but patients may infrequently experience headache, dizziness, nausea, and skin rashes.

#### Mnemonic for Zanamivir
To easily recall the most highly tested points about Zanamivir, remember the word **ZANAMIVIR**:

* **Z**ero oral absorption (Bioavailability < 5%)
* **A**sthma/COPD contraindication (Triggers bronchospasm)
* **N**euraminidase inhibitor
* **A** and B influenza coverage
* **M**ust use within 48 hours of symptoms
* **I**nhaled route only (Dry powder)
* **V**irions cannot detach from host
* **I**ndicated for Oseltamivir-resistant strains
* **R**enal excretion (100% unchanged for the absorbed fraction)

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
