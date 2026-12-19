---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1257
---

# Pemetrexed

Pemetrexed is a highly effective antineoplastic agent belonging to the class of [[antimetabolites]], specifically functioning as a folic acid analogue or folate antagonist. It shares several pharmacological similarities with [[methotrexate]] but features distinct mechanisms, indications, and toxicity-management protocols.

#### Mechanism of Action
Pemetrexed disrupts critical pathways required for cell replication and survival by targeting multiple enzymes involved in purine synthesis and pyrimidine synthesis. 
*   **Primary Target:** It primarily acts as a thymidylate synthase inhibitor, halting the synthesis of thymidine nucleotides essential for DNA replication.
*   **Secondary Target:** It also functions as a dihydrofolate reductase (DHFR) inhibitor, similar to methotrexate. However, unlike methotrexate, the intracellular pool of tetrahydrofolic acid (THFA) is not markedly reduced by this secondary action.

> [!warning] Diagram Alert
> Flowchart demonstrating the intracellular entry of Pemetrexed via the folate carrier, its subsequent polyglutamation by FPGS, and the downstream inhibition of Thymidylate Synthase and Dihydrofolate Reductase, ultimately leading to halted DNA synthesis.

#### Pharmacokinetics & Intracellular Activation
To exert its cytotoxic effects, pemetrexed requires active transport and structural modification within the target [[Molecualr Basis of Cancer|cancer cell]]:
1.  **Cellular Entry:** The drug utilizes the folate carrier to cross the [[cell membrane]] and enter the [[cytoplasm]].
2.  **Activation:** Once inside, it undergoes transformation into a polyglutamate form. This crucial reaction is catalyzed by the enzyme folylpolyglutamate synthetase (FPGS). 
3.  **Efficacy:** The formation of polyglutamates dramatically enhances the drug's inhibitory activity and prolongs its retention within the neoplastic cells.

#### Clinical Indications
Pemetrexed is utilized extensively in modern oncology protocols, primarily for thoracic malignancies. 
*   **First-line treatments:** It is strongly indicated for the treatment of mesothelioma and non-small cell lung cancer (NSCLC). In these settings, it is very frequently administered in combination with [[cisplatin]].
*   **Additional uses:** Off-label or combination therapies sometimes utilize pemetrexed for the management of [[breast carcinoma]], bladder cancer, and [[colorectal cancer]].

#### Adverse Effects
The toxicity profile of pemetrexed is significant and requires close monitoring.
*   **Hematologic:** Myelosuppression (including [[neutropenia]] and [[Definition and Classification of Anemia|anemia]]) is a major dose-limiting toxicity.
*   **Dermatologic:** A painful, itching, erythematous rash known as hand-foot syndrome (or palmar-plantar erythrodysesthesia) is quite common.
*   **Gastrointestinal:** Mucositis, stomatitis, and severe [[Epidemiology & control of acute diarrheal disease|diarrhea]] frequently occur. 

#### Toxicity Management & Precautions
A hallmark of pemetrexed therapy is the mandatory premedication protocol required to attenuate its severe hematologic, gastrointestinal, and dermatologic toxicities. 

| Premedication / Supplement | Primary Purpose | Rationale / Notes |
| :--- | :--- | :--- |
| **[[Folic Acid\|Folic acid]]** | Prevents myelosuppression & GI toxicity | Reverses/minimizes host toxicity without compromising the antineoplastic efficacy. |
| **[[Vitamin B12]]** | Prevents myelosuppression & GI toxicity | Administered along with folic acid to attenuate hematologic damage. |
| **Corticosteroids (e.g., [[Dexamethasone]])** | Prevents hand-foot syndrome | Pretreatment significantly reduces the incidence of severe cutaneous reactions and inflammatory rashes. |

**Important Drug Interaction:** 
*   Patients receiving pemetrexed must avoid NSAIDs (Non-steroidal anti-inflammatory drugs).
*   **Reasoning:** NSAIDs decrease pemetrexed clearance from the body, leading to drug accumulation and an increased risk of severe toxicity.

#### Dosage & Administration
*   **Standard Dose:** Administered at **500 mg/m²** via intravenous infusion. 
*   **Frequency:** Typically given every 3 weeks (21-day cycle). 

***

**Mnemonic to remember Pemetrexed features: "PEMETREX"**
*   **P** - **P**remedicate with B12, Folate, and Dexamethasone 
*   **E** - **E**nters via folate carrier
*   **M** - **M**esothelioma & Myelosuppression
*   **E** - **E**xcretion delayed by NSAIDs (Avoid them!)
*   **T** - **T**hymidylate synthase inhibitor 
*   **R** - **R**ash (Hand-foot syndrome)
*   **E** - **E**very 3 weeks (IV dosing)
*   **X** - **X**-tra glutamates added inside cell (polyglutamation by FPGS)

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
