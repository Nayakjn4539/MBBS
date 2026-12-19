---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1130
---

# Non-nucleoside Reverse Transcriptase Inhibitors

### Non-nucleoside Reverse Transcriptase Inhibitors (NNRTIs)

Non-nucleoside reverse transcriptase inhibitors (NNRTIs) constitute a major class of antiretroviral drugs used fundamentally in the management of [[human immunodeficiency virus]] (HIV-1) infections. 

> [!warning] Diagram Alert
> Illustration of the HIV life cycle highlighting the allosteric binding of NNRTIs to the reverse transcriptase enzyme, causing a conformational shift.

#### Mechanism of Action
*   **Allosteric Inhibition:** NNRTIs are highly selective, noncompetitive inhibitors of the HIV-1 reverse transcriptase enzyme. They bind directly to a hydrophobic pocket located adjacent to the active catalytic site of the enzyme.
*   **Conformational Change:** Upon binding, they induce a structural conformational change that dramatically reduces the activity of the enzyme, effectively halting viral [[DNA Replication|DNA synthesis]].
*   **No Activation Required:** Unlike [[nucleoside reverse transcriptase inhibitors]] (NRTIs), NNRTIs do not require intracellular activation or phosphorylation by host cellular kinases to exert their effect. 
*   **Target Specificity:** They are exclusively active against HIV-1 and possess no activity against HIV-2, other retroviruses, or host cell DNA polymerases.

#### General Class Characteristics
*   **Drug Resistance:** High-level [[Abacavir#Viral Resistance|viral resistance]] can develop rapidly through a single-amino-acid mutation in the NNRTI-binding pocket (most commonly at codons 103 or 181). Because of this low genetic barrier, NNRTIs exhibit extensive cross-resistance and must never be used as monotherapy or added as the sole active agent to a failing antiretroviral regimen.
*   **Metabolism & Drug Interactions:** All approved NNRTIs are eliminated via hepatic [[Cellular Metabolism|metabolism]] by the [[cytochrome P450]] (CYP450) system, causing a high incidence of pharmacokinetic [[drug interactions]]. [[Efavirenz]], [[Etravirine]], and [[HIV  AIDS\|Nevirapine]] are moderate to potent inducers of CYP3A4 (and CYP2B6), whereas [[Delavirdine]] acts as a CYP3A4 inhibitor.
*   **Adverse Effects:** A high incidence of [[Hypersensitivity#Hypersensitivity Reactions|hypersensitivity reactions]] is seen across the class, most notably manifesting as a maculopapular rash.

#### Specific NNRTI Agents

| Drug | Clinical Pearls & [[Nicotine#Pharmacokinetics\|Pharmacokinetics]] | Notable Adverse Effects |
| :--- | :--- | :--- |
| **Efavirenz (EFV)** | Administered once daily. Best taken on an empty stomach at bedtime to reduce side effects. Safe to co-administer with [[rifampin]] for patients co-infected with [[tuberculosis]]. | Prominent CNS side effects: dizziness, dysphoria, insomnia, impaired concentration, and vivid or disturbing dreams. Skin rash is also common (27%). |
| **Nevirapine (NVP)** | Extensively metabolized and causes autoinduction of its own CYP450 enzymes, requiring a 2-week dose escalation at initiation. Used to prevent mother-to-child transmission of HIV. | High risk of severe [[Alcohol Toxicity\|hepatotoxicity]] and life-threatening skin reactions like [[Stevens-Johnson syndrome]] and [[toxic epidermal necrolysis]]. |
| **[[Rilpivirine]] (RPV)** | Smallest tablet size, making it ideal for patients with [[dysphagia]]. Absorption is highly dependent on an acidic gastric pH; must be taken with a normal-to-high-calorie meal and avoid [[proton pump inhibitors]]. | Generally better tolerated with fewer CNS side effects than Efavirenz, but can cause QTc interval prolongation and depression. |
| **Etravirine (ETR)** | A second-generation NNRTI that possesses conformational flexibility allowing it to bind to mutated [[reverse transcriptase]]. Active against many HIV strains resistant to first-generation NNRTIs. Must be taken with food. | Skin rash is the most notable side effect (17%), resolving spontaneously in most cases. |
| **Doravirine** | Recently approved NNRTI with a 15-hour half-life and no CYP3A4 autoinduction. | Generally well tolerated, lacking the profound CNS profile of Efavirenz. |
| **Delavirdine (DLV)** | Rarely used in modern practice due to the requirement for thrice-daily dosing and inferior antiviral efficacy. | High toxicity profile and acts as a CYP450 inhibitor. |

#### Memory Aids

**Mnemonic for NNRTI features:** **"NNRTI"**
*   **N**o phosphorylation needed (unlike NRTIs).
*   **N**oncompetitive inhibitors (bind allosteric site).
*   **R**ash is common (monitor for SJS/TEN).
*   **T**errible dreams and CNS effects (Efavirenz).
*   **I**nducers of CYP450 (mostly, though delavirdine is an inhibitor).

**Mnemonic for NNRTI Drug Names:** "**E**very **N**ew **R**etrovirus **D**emands **E**xtra **D**iligence"
*   **E**favirenz
*   **N**evirapine
*   **R**ilpivirine
*   **D**elavirdine
*   **E**travirine
*   **D**oravirine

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
