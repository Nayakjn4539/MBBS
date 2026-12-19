---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 816
---
# Aprepitant

## Overview & Mechanism of Action
Aprepitant is a highly selective Substance P / Neurokinin-1 receptor antagonist (NK1 receptor antagonist) used primarily as an antiemetic agent. 
*   **Target:** It targets and binds to the NK1 receptor located in the area postrema and the vomiting center of the brain, effectively blocking the actions of substance P.
*   **Prodrug:** [[Fosaprepitant]] is the intravenous prodrug form of aprepitant, which gets converted to active aprepitant within the body.

## Indications & Therapeutic Uses
*   **Chemotherapy-Induced Nausea and Vomiting (CINV):** Indicated for the prevention of CINV in patients receiving highly or moderately emetogenic chemotherapy regimens.
*   **Delayed Emesis:** Unlike many other antiemetics, it is uniquely effective in preventing the delayed phase of CINV, which typically occurs 24 hours or more after chemotherapy administration.
*   **Combination Therapy:** It is almost always administered as part of a three-drug regimen alongside a corticosteroid (like [[Dexamethasone]]) and a 5-HT3 receptor antagonist (like [[Ondansetron]]). This combination exhibits greater efficacy than using the individual drugs alone.

## Pharmacokinetics & Dosage
*   **Route of Administration:** Aprepitant is administered orally, whereas its prodrug fosaprepitant is given intravenously.
*   **Half-life:** It has a plasma half-life (t½) of approximately 12 hours.
*   **Metabolism:** Undergoes extensive hepatic metabolism primarily via the cytochrome P450 system, specifically the CYP3A4 isoenzyme.
*   **Standard Dosing for CINV:** 125 mg given 1 hour before chemotherapy, followed by 80 mg daily for the next two days.

## Adverse Effects
The drug is generally well-tolerated, but reported adverse effects include:
*   Fatigue and weakness
*   Dizziness
*   [[Acute Diarrhoeal Diseases|Diarrhea]] and abdominal pain
*   Hiccups

## Drug Interactions
Aprepitant is subject to numerous and critical drug-drug interactions due to its complex relationship with the cytochrome P450 system:
*   **CYP3A4 Substrate and Modulator:** It acts as both an inducer and a dose-dependent inhibitor of CYP3A4. 
*   **CYP2C9 Inducer:** It is an inducer of CYP2C9.
*   **Co-administration Warnings:** Because it alters the metabolism of other drugs that are substrates of these enzymes, it should **not** be co-administered with strong CYP3A4 inhibitors (e.g., [[Clarithromycin]]) or strong CYP3A4 inducers (e.g., St. John's wort).

---

**Mnemonic to remember Aprepitant:**
**A-P-R-E-P-I-T-A-N-T**
*   **A**rea postrema target
*   **P**revents delayed CINV
*   **R**eceptor NK1 antagonist
*   **E**nzyme interactions (CYP3A4, CYP2C9)
*   **P**rodrug is Fosaprepitant
*   **I**ndicated for emetogenic chemotherapy
*   **T**hree-drug regimen (with Dexamethasone + 5-HT3 antagonist)
*   **A**bdominal pain & hiccups (side effects)
*   **N**eurokinin / Substance P block
*   **T**welve hour half-life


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
