---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1156
---

# Pre Exposure Prophylaxis regimens for HIV Infection

### [[Rabies#Pre-Exposure Prophylaxis|Pre-Exposure Prophylaxis]] (PrEP) for HIV Infection

**Definition:** Pre-Exposure Prophylaxis (PrEP) is the continuous administration of targeted Antiretroviral Drugs to HIV-negative individuals who are at high risk of exposure, to prevent the establishment of HIV infection. 

#### Recommended PrEP Regimens

| Regimen | Drug Class | Clinical Notes & Efficacy |
| :--- | :--- | :--- |
| **TDF + FTC** <br>(Tenofovir disoproxil fumarate + [[Emtricitabine]]) | Nucleoside/Nucleotide Reverse Transcriptase Inhibitors | FDA-approved for adult HIV preexposure prophylaxis. It is the most widely utilized baseline regimen globally. |
| **TAF + FTC** <br>(Tenofovir alafenamide + Emtricitabine) | Nucleoside/Nucleotide Reverse Transcriptase Inhibitors | FDA-approved for prophylaxis in adults. TAF has the major advantage of inducing less long-term nephrotoxicity and bone mineral density loss compared to TDF. |
| **TDF + 3TC** <br>([[Tenofovir]] + [[Lamivudine]]) | Nucleoside/Nucleotide Reverse Transcriptase Inhibitors | Recognized alternative standard regimen for pre-exposure prophylaxis in certain regions or guidelines. |

> [!warning] Diagram Alert
> Flowchart demonstrating the screening of a high-risk patient, confirming negative HIV status, initiation of the PrEP regimen, and schedule for regular follow-up testing and renal monitoring

#### Target Population for PrEP
PrEP is specifically indicated for adults at high risk of acquiring HIV infection. Common candidates include:
*   **Serodiscordant couples** (one partner is HIV-positive, and the other is HIV-negative).
*   Individuals engaging in high-risk sexual behaviors (e.g., inconsistent condom use, multiple concurrent partners, commercial sex workers, men who have sex with men).
*   Persons with a history of intravenous drug use who share injection equipment.

#### Mechanism of Action
*   **Drug Class:** Both Tenofovir and Emtricitabine/Lamivudine are categorized as **Nucleoside/Nucleotide Reverse Transcriptase Inhibitors (NRTIs)**.
*   **Action:** Following cellular entry, these drugs are phosphorylated by host cellular kinases into their active triphosphate forms (e.g., Emtricitabine 5'-triphosphate).
*   **Target:** They act as competitive inhibitors of the viral **[[reverse transcriptase]]** enzyme.
*   **Result:** Because these analogues lack a complete ribose ring or a 3'-hydroxyl group, their incorporation into the nascent viral DNA causes immediate **DNA chain termination**. This fundamentally prevents the synthesis of proviral DNA from viral RNA, blocking the infection of the susceptible host cells.

#### Clinical Pharmacology & Toxicities
*   **Tenofovir disoproxil fumarate (TDF):** May cause nephrotoxicity and decreased bone mineral density over time.
*   **Tenofovir alafenamide (TAF):** Circulates largely as an uncleaved prodrug and concentrates inside target cells before conversion. This results in significantly lower circulating concentrations of free Tenofovir, mitigating the renal and bone toxicities seen with TDF. 
*   **Emtricitabine (FTC):** One of the least toxic antiretroviral drugs. However, prolonged exposure has been uniquely associated with hyperpigmentation of the skin, classically manifesting on the palms and soles.
*   **Lamivudine (3TC):** Very well tolerated, with occasional reports of minor headache or nausea. 

#### Important Clinical Precautions
*   **[[Viral Hepatitis B and C\|Hepatitis B Virus]] (HBV) Co-Infection Warning:** Both Tenofovir and Emtricitabine/Lamivudine have potent clinical activity against Hepatitis B virus. If a patient is prescribed PrEP and harbors an undiagnosed HBV infection, abrupt discontinuation of the PrEP regimen can precipitate a severe rebound of HBV replication and an acute exacerbation of hepatitis.
*   **Confirmation of HIV-Negative Status:** Before initiating PrEP, individuals MUST have a confirmed negative HIV test. Initiating a dual-NRTI regimen in an undiagnosed HIV-positive patient will quickly exert selective pressure, leading to the development of **drug-resistant HIV** (e.g., K65R or M184V mutations), which severely compromises future Antiretroviral therapy options.

**Mnemonic for PrEP Core Drugs**
To remember the primary drugs used for Pre-Exposure Prophylaxis, remember **"T.E.A.M. Prevent"**:
*   **T**enofovir (TDF or TAF)
*   **E**mtricitabine
*   **A**re
*   **M**edications for **Prevent**ion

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
