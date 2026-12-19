---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1148
---

# Integrase Inhibitors

### Integrase Strand Transfer Inhibitors (INSTIs)

Integrase Strand Transfer Inhibitors (INSTIs) represent a highly potent class of antiretroviral drugs used in the treatment of [[human immunodeficiency virus]] ([[HIV  AIDS|HIV]]) infection. They are increasingly preferred in first-line ART regimens due to their high efficacy, excellent tolerability, and low toxicity profile compared to older antiretroviral classes.

#### Mechanism of Action
*   **Target Enzyme:** HIV integrase (encoded by the *pol* gene).
*   **Process Blocked:** Following reverse transcription, the viral genetic material (now proviral DNA) enters the host cell nucleus. HIV integrase is responsible for splicing or "integrating" this viral DNA into the host cell DNA (Step 5 of the HIV life cycle). 
*   **Inhibition:** INSTIs competitively bind to the active site of the HIV integrase enzyme, blocking the strand transfer step. This leaves the viral DNA unintegrated, halting viral replication and preventing the establishment of a permanent viral reservoir in that specific cell.

> [!warning] Diagram Alert
> mechanism of action of integrase strand transfer inhibitors showing the blockade of proviral dna integration into the host cell nucleus and genome

#### General Pharmacokinetics & Drug Interactions
*   **Metabolism:** Unlike many other antiretrovirals that depend heavily on the CYP450 system, INSTIs are primarily metabolized via **glucuronidation** (specifically by the uridine diphosphate glucuronosyltransferase enzyme, UGT1A1). 
*   **Polyvalent Cation Interaction:** INSTIs strongly chelate with polyvalent cations (e.g., [[calcium]], [[magnesium]], [[iron]], aluminium). Co-administration with antacids, laxatives, [[sucralfate]], or mineral supplements severely decreases INSTI absorption. 
    *   *Management:* Administration must be staggered (take the INSTI 2 hours before or 6 hours after the cation-containing product).
*   **Enzyme Inducers:** Strong inducers of UGT1A1 or CYP enzymes (such as [[rifampin]], [[efavirenz]], or ritonavir-boosted [[protease inhibitors]]) can significantly lower INSTI plasma concentrations.

---

### Key Drugs in the Class

> **Mnemonic for Drug Recognition:**
> All Integrase Inhibitors end with the suffix **"-tegravir"** 
> *Think:* **"TEGR"** for **InTEGRase**. 

#### 1. [[Raltegravir]] (RAL)
*   **Characteristics:** First-generation integrase inhibitor. Active against both HIV-1 and HIV-2. 
*   **Pharmacokinetics:** 
    *   Metabolized exclusively by UGT1A1-mediated O-glucuronidation.
    *   Plasma half-life (t1/2) is approximately 9 hours.
*   **Dosing:** Standard dosage is 400 mg twice daily (BD), administered alongside two [[Nucleoside Reverse Transcriptase Inhibitors]] (NRTIs).
*   **Adverse Effects:**
    *   Generally well-tolerated.
    *   Mild gastrointestinal disturbances (nausea, [[diarrhoea]]).
    *   Headache, insomnia, and weakness.
    *   Can potentially cause [[Muscular Dystrophy|myopathy]] or elevated [[creatine kinase]].

#### 2. [[Dolutegravir]] (DTG)
*   **Characteristics:** Second-generation integrase inhibitor. Active against HIV-1 and HIV-2. It retains activity against many **raltegravir-resistant HIV strains** and has a higher genetic barrier to resistance.
*   **Pharmacokinetics:**
    *   Cleared predominantly by UGT1A1 with a minor contribution from CYP3A. 
    *   Longer half-life of roughly 12 to 14 hours allows for **once-daily (OD) dosing**.
*   **Dosing Adjustments:** 
    *   Standard dose: 50 mg OD.
    *   Dose is doubled (50 mg BD) if co-administered with strong enzyme inducers (e.g., rifampin, efavirenz) or if integrase resistance is suspected.
    *   Avoid combinations with [[Nevirapiine#Nevirapine|nevirapine]] and [[etravirine]].
*   **Specific Drug Interactions:** 
    *   Dolutegravir inhibits the renal organic cation transporter 2 (OCT2). 
    *   This inhibition can double the plasma concentrations of [[Anti-Diabetic Drugs|metformin]], requiring careful monitoring and potential dose reduction of metformin.
*   **Adverse Effects:**
    *   Nausea, diarrhoea, and insomnia.
    *   Skin rashes and [[Hypersensitivity#Hypersensitivity Reactions|hypersensitivity reactions]].
    *   Occasional [[Alcohol Toxicity|hepatotoxicity]].

---

### Comparison of Key Integrase Inhibitors

| Feature | Raltegravir | Dolutegravir |
| :--- | :--- | :--- |
| **Generation** | 1st Generation | 2nd Generation |
| **Standard Dosing** | 400 mg Twice Daily (BD) | 50 mg Once Daily (OD) |
| **Barrier to Resistance**| Lower | Higher (active against RAL-resistant strains) |
| **Metabolism** | Purely UGT1A1 | Mainly UGT1A1, minor CYP3A |
| **Notable Interactions** | Chelation with antacids; induced by rifampin | Inhibits OCT2 (increases metformin levels); chelation with antacids |
| **Unique Toxicity** | Myopathy | Hepatotoxicity, Hypersensitivity |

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
