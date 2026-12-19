---
status: pending
tags: []
subject: Pharmacology
topic: Antiretroviral Drugs
up: 1140
---

# Darunavir

Darunavir is a potent, second-generation Protease Inhibitor (PI) used as a core component of antiretroviral therapy (ART) for the treatment of [[HIV  AIDS|HIV infection]]. 

#### Mechanism of Action
* **Target:** Binds directly to the active site of the HIV protease enzyme.
* **Action:** It competitively inhibits the cleaving function of HIV protease, preventing the cleavage of the large viral Gag-Pol polyprotein into functional, mature viral proteins (such as [[reverse transcriptase]], integrase, and structural core proteins).
* **Result:** This results in the release of immature, non-infectious virions from the host cell, thereby halting further rounds of viral infection.
* **Key Distinction:** Unlike NRTIs, Darunavir and other PIs do not require intracellular activation (phosphorylation) by host cellular kinases. Because they act at a late step in the [[Human-Immunodeficiency Virus#Viral Replication Cycle|viral replication cycle]] (maturation), they are highly effective in both newly infected and chronically infected cells.

> [!warning] Diagram Alert
> Structure of HIV-1 protease with Darunavir bound in the active site showing the prevention of Gag-Pol polyprotein cleavage into mature viral proteins

#### Pharmacokinetics and Boosting strategy
* **CYP450 Metabolism:** Like most PIs, Darunavir is extensively metabolized in the liver by the CYP3A4 isoenzyme.
* **Pharmacokinetic Boosting:** To achieve optimal therapeutic plasma concentrations, reduce the daily pill burden, and decrease drug clearance, Darunavir is almost always co-administered with a low, sub-therapeutic dose of [[Ritonavir]] (denoted as **Darunavir/r**) or Cobicistat. 
* **Mechanism of Boosting:** Ritonavir acts as a potent CYP3A4 inhibitor, which significantly reduces the first-pass metabolism of Darunavir and prolongs its systemic half-life. 

#### Clinical Indications
* Used strictly in combination with at least two other antiretroviral drugs (typically an NRTI backbone or alongside an NNRTI like [[Etravirine]]).
* Highly effective for both **treatment-naïve** and **treatment-experienced** HIV patients.
* **High Resistance Barrier:** Darunavir is specifically noted for having a higher barrier to [[Abacavir#Viral Resistance|viral resistance]] compared to first-generation PIs, making it highly valuable in salvage therapy for patients who have failed prior PI-based regimens.

#### Adverse Effects
As a class, [[Protease Inhibitors]] share several distinct and potentially severe metabolic adverse effects:
* **Metabolic Syndrome:**
  * **Lipodystrophy:** Abnormal fat redistribution characterized by abdominal obesity, a "buffalo hump" (cervicodorsal fat pad), and wasting of fat in the face and limbs.
  * **[[Hyperlipidemia|Dyslipidemia]]:** Elevated serum triglycerides and cholesterol, which may require dietary lipid restriction or concurrent statin therapy.
  * **Insulin resistance:** Can lead to the exacerbation or new onset of [[diabetes mellitus]].
* **Gastrointestinal:** Nausea, vomiting, diarrhea, and general gastrointestinal intolerance are common, often reducing patient compliance.
* **Neurological:** Headache, dizziness, and limb/facial tingling or numbness.

#### Drug Interactions
| Interacting Drug / Class | Mechanism & Consequence |
| :--- | :--- |
| **CYP3A4 inducers** (e.g., [[Rifampin]]) | Induces metabolism of Darunavir, significantly reducing its plasma concentration and leading to therapeutic failure and emergence of [[drug resistance]]. Co-administration is generally contraindicated. |
| **CYP3A4 substrates** | Because **Darunavir/r** contains Ritonavir (a strong CYP3A inhibitor), it can dramatically increase the plasma concentrations of other medications metabolized by this pathway, risking severe toxicity. |

> **Mnemonic:** 
> **"Navir tease a Protease"** 
> All protease inhibitors end in the suffix **-navir** (e.g., Daru**navir**, Rito**navir**, Ataza**navir**). They prevent the virus from maturing, so the virus **"navir"** grows up!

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
