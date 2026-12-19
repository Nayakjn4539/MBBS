---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1142
---

# Nelfinavir

**Drug Class:** Protease Inhibitor (PI)
**Target Pathogen:** [[Human Immunodeficiency Virus]] ([[HIV  AIDS|HIV]])

#### Mechanism of Action
*   Nelfinavir acts at a late step in the HIV replication cycle during the maturation of newly formed virus particles.
*   It competitively binds to the active site of the HIV protease enzyme, interfering with its essential cleaving function.
*   Normally, this viral enzyme cleaves the large, inert viral polyprotein into functional structural proteins and enzymes (such as [[reverse transcriptase]] and integrase) required for viral replication.
*   Inhibition of this process results in the production of immature, non-infectious viral progeny, effectively preventing further rounds of cellular infection.
*   Unlike [[nucleoside reverse transcriptase inhibitors]] (NRTIs), it does not require intracellular activation by phosphorylation and is highly effective in both newly and chronically infected cells.

> [!warning] Diagram Alert
> Mechanism of action of HIV protease inhibitors showing Nelfinavir binding to the active site of the HIV protease enzyme and preventing viral polyprotein cleavage

#### Pharmacokinetics (ADME)
*   **Absorption:** Nelfinavir is administered orally and has a systemic bioavailability of greater than 20%. The co-administration of the drug with high-fat meals substantially increases its bioavailability.
*   **Metabolism:** While most [[protease inhibitors]] are primarily metabolized by the CYP3A4 isoenzyme, Nelfinavir is uniquely metabolized predominantly by CYP2C19. However, its major active metabolite is cleared by CYP3A4. 
*   **Autoinduction:** Along with a few other PIs (like [[Ritonavir]] and [[Lopinavir]]), Nelfinavir induces its own metabolism over time. 
*   **Half-life:** The plasma half-life of the drug ranges from 2 to 8 hours.

#### Clinical Pharmacology & Dosing Considerations
*   **Lack of Pharmacokinetic Boosting:** A common prescribing strategy in antiretroviral therapy (ART) is the "boosted PI regimen," where a subtherapeutic dose of Ritonavir (100 mg) is added to strongly inhibit CYP3A4, thereby increasing the bioavailability, reducing the clearance, and prolonging the half-life of the companion PI. 
*   **EXCEPTION:** Nelfinavir is the exception to this rule and should **not** be combined with Ritonavir for pharmacokinetic boosting. This is because the clearance of Nelfinavir is driven mainly by CYP2C19, an enzyme that is *not* inhibited by Ritonavir.

#### Therapeutic Uses
*   Used exclusively in combination regimens (typically with two NRTIs or one NRTI plus one NNRTI) for the management of HIV infection.
*   Protease inhibitors are generally not used as first-line initial therapy; they are often reserved for patients experiencing virologic failure on earlier regimens to avoid prematurely restricting second-line options.
*   Monotherapy is strictly contraindicated due to the rapid emergence of resistance through the selection of resistant viral mutants.

#### Adverse Effects
Like other drugs in the Protease Inhibitor class, Nelfinavir is associated with both short-term intolerances and long-term metabolic derangements:
*   **Gastrointestinal Effects:** Gastrointestinal intolerance is a prominent clinical feature. Patients frequently report [[Epidemiology & control of acute diarrheal disease|diarrhea]], nausea, abdominal pain, and flatulence.
*   **Metabolic Complications:** Long-term use of PIs is notoriously associated with significant metabolic shifts, including:
    *   **Lipodystrophy syndrome:** Characterized by altered fat distribution, leading to abdominal obesity, a cervicodorsal fat pad ("buffalo hump"), and wasting of the limbs and face.
    *   **Dyslipidaemia:** Significant elevations in plasma [[triglycerides]] and [[cholesterol]], often necessitating dietary lipid restrictions or concurrent statin therapy.
    *   **Insulin resistance:** May precipitate or exacerbate [[Diabetes mellitus]].
*   **Neurological and Systemic Effects:** Can include asthenia (weakness), headache, dizziness, and limb/facial tingling and numbness.
*   **Dermatological Effects:** Skin rashes can occasionally occur during therapy.

#### Drug Interactions
*   All approved protease inhibitors have a strong potential for metabolic drug interactions.
*   Coadministration of broad enzyme inducers like [[Rifampin]] (often required for treating [[Tuberculosis]] co-infection) can markedly induce PI metabolism, drastically reducing plasma drug levels and rendering the antiretroviral regimen ineffective.

> **Mnemonic to remember Nelfinavir's Unique Features:**
> **NEL**finavir at age **19**: 
> **N**o **E**nhancement by **L**ow-dose Ritonavir (Because it is metabolized by CYP2C19, not primarily CYP3A4).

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
