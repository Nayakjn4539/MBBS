---
status: pending
tags: []
subject: Pharmacology
topic: Anticancer Drugs
up: 1288
---

# Epirubicin

Epirubicin is a newer antineoplastic agent belonging to the Anthracycline class of antibiotics. It possesses a mechanism of action and pharmacological properties that are highly similar to [[Doxorubicin]], but it features a slightly different toxicity profile and dosage limitation.

#### Mechanism of Action
Because it is an analogue of doxorubicin, its mechanism of action includes:
*   **DNA Intercalation:** It inserts itself between base pairs of the DNA double helix, thereby inhibiting DNA and RNA synthesis.
*   **Enzyme Inhibition:** It inhibits Topoisomerase II, preventing DNA transcription and replication.
*   **Free Radical Generation:** Generates cytotoxic free radicals, which are primarily responsible for its dose-dependent Cardiotoxicity. 

> [!warning] Diagram Alert
> Mechanism of action of Anthracyclines showing DNA intercalation, topoisomerase II inhibition, and free radical generation

#### Therapeutic Indications
Epirubicin is widely used in various solid tumors, both as a single agent and in combination chemotherapy regimens. 
*   **Primary Indication:** Adjuvant therapy for [[Breast carcinoma]].
*   **Other Indications:** 
    *   Gastroesophageal carcinoma
    *   [[Pancreatic carcinoma]]
    *   Ovarian carcinoma
    *   Hepatic carcinoma
    *   Bladder carcinoma

#### Administration and Dosage
*   **Route:** Intravenous (i.v.) administration only. 
*   **Standard Dosage:** 60–90 mg/m² administered slowly intravenously over 5 minutes, repeated every 3 to 4 weeks.
*   **Maximum Cumulative Dose:** The total lifetime cumulative dose is strictly restricted to **< 900 mg/m²** to minimize the risk of severe Cardiotoxicity.
*   **Dose Adjustment:** Essential in patients with Hepatic dysfunction.
*   **Common Brands:** ALRUBICIN, EPIRUBITEC (supplied as 10 mg, 50 mg vials to be reconstituted with diluent to 2 mg/ml solution).

#### Adverse Effects
The adverse effect profile of Epirubicin shares features with other anthracyclines but presents specific notable reactions:
*   **Cardiac:** Dose-related Cardiotoxicity (can manifest as arrhythmias or congestive heart failure).
*   **Dermatological/Mucosal:** [[Alopecia Areata|Alopecia]] (hair loss), hyperpigmentation of the skin and oral mucosa, and painful oral ulcers (Stomatitis/mucositis).
*   **Gastrointestinal:** Nausea, vomiting, and generalized GI symptoms.
*   **Hematological:** Bone marrow suppression.
*   **Metabolic:** Tumor lysis syndrome.
*   **Systemic:** Fever.
*   **Genitourinary:** Urine may turn red (patients must be counseled about this benign but alarming side effect).

#### Drug Interactions and Monitoring

| Category | Details to Remember |
| :--- | :--- |
| **Major Drug Interactions** | • **[[Trastuzumab]]:** Concurrent use significantly increases the risk of Cardiotoxicity.<br>• **[[Phenytoin]]:** Interaction affects therapeutic levels.<br>• **[[Digoxin]]:** Interaction affects cardiac monitoring and levels. |
| **Routine Monitoring** | • **Cardiac Function:** Mandatory baseline and periodic assessment via Echocardiography (ECHO) or MUGA scan to track ejection fraction.<br>• **Hematology:** Complete blood count (CBC) to monitor for bone marrow suppression.<br>• **Organ Function:** Renal and hepatic function tests (adjust dose if hepatic dysfunction is present). |

> **Mnemonic for Epirubicin:** **EPI-RED**
> **E** - **ECHO** / MUGA scan strictly required for cardiac monitoring
> **P** - **Phenytoin** & Trastuzumab interactions
> **I** - **Intercalates** DNA
> **RED** - **Red** urine output (counsel patient!) and maximum cumulative dose must be read carefully (< 900 mg/m²)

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
