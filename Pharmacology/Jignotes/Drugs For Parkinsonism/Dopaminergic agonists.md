---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Parkinsonism
up: 436
---

# Dopaminergic agonists

### Dopaminergic Agonists in Parkinson's Disease

Dopaminergic agonists (or Dopamine receptor agonists) are a major class of medications used in the management of [[Parkinson's disease]] (PD). Unlike [[Dopamine Precursor - Levodopa\|Levodopa]], which must be enzymatically converted into [[Dopamine Precursor - Levodopa|Dopamine]] by dopa decarboxylase to be active, these agents exert their therapeutic effects by directly binding to and activating postsynaptic Dopamine receptors (primarily D2 receptors and D3 receptors) in the striatum and [[substantia nigra]]. 

> [!warning] Diagram Alert
> Flowchart comparing the mechanism of action of Levodopa (requiring enzymatic conversion) versus Dopaminergic Agonists (direct receptor activation) at the dopaminergic synapse

#### Classification of Dopaminergic Agonists
These agents are broadly classified based on their chemical structure into two main groups: **Ergot derivatives** and **Non-ergot derivatives**.

| Class | Drug Name | Key Pharmacological Features |
| :--- | :--- | :--- |
| **Ergot Derivatives** | [[Bromocriptine]] | Synthetic ergot alkaloid; acts as a strong D2 receptor agonist and a weak D1 receptor agonist. Rarely used today due to severe fibrotic and vasospastic side effects. |
| **Non-Ergot Derivatives** | Pramipexole | Orally administered; preferred over ergot derivatives. High affinity for D3 receptors. Also indicated for restless legs syndrome. |
| | Ropinirole | Orally administered; extensively metabolized in the liver by the CYP1A2 isoenzyme. Also indicated for restless legs syndrome. |
| | Rotigotine | Formulated exclusively as a continuous transdermal patch to provide stable 24-hour drug delivery. |
| | Apomorphine | Injectable agent (subcutaneous) used exclusively as "rescue therapy" for severe motor fluctuations. |

#### Clinical Indications and Treatment Strategy
*   **Early/Mild Parkinson's Disease:** Non-ergot dopamine agonists are often used as first-line monotherapy in younger patients (typically <65 years of age). Using these agents early helps to delay the initiation of Levodopa, thereby delaying the onset of debilitating levodopa-induced dyskinesias and motor fluctuations.
*   **Advanced Parkinson's Disease:** Used as adjunctive therapy alongside Levodopa/Carbidopa to permit a reduction in the Levodopa dose, smooth out motor control, and reduce "off" periods.
*   **Rescue Therapy:** Subcutaneous Apomorphine is utilized specifically for rapid, temporary relief of severe "off" episodes (akinesia/rigidity) in advanced PD.

#### Profile of Specific Non-Ergot Agents

**1. Pramipexole and Ropinirole**
*   *Pharmacokinetics:* Ropinirole metabolism is strictly dependent on CYP1A2. Co-administration with strong CYP1A2 inhibitors (such as fluoroquinolone antibiotics or [[fluvoxamine]]) can drastically increase Ropinirole serum levels, necessitating dose adjustments.
*   *Additional Uses:* Both agents are FDA-approved for the treatment of severe restless legs syndrome.

**2. Rotigotine**
*   *Delivery:* Delivered via a transdermal patch applied once daily. It bypasses the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] and avoids first-pass metabolism, preventing the peaks and troughs seen with oral medications. 

**3. Apomorphine**
*   *Action:* Extremely rapid onset but very short duration of action. 
*   *Premedication Requirement:* Causes profound nausea and vomiting due to intense stimulation of the chemoreceptor trigger zone. Patients must be pretreated with the antiemetic Trimethobenzamide for at least 3 days prior to the first Apomorphine injection.
*   *Contraindication:* **Absolutely contraindicated** for use with 5-HT3 antagonists (e.g., [[Ondansetron]]) due to the risk of severe orthostatic hypotension and loss of consciousness.

#### Adverse Effects
The adverse effect profile of dopaminergic agonists is a major limiting factor for their use, particularly in older adults who are more susceptible to central nervous system side effects. 

**Central Nervous System (CNS) Effects:**
*   **Impulse Control Disorders (ICDs):** A unique and highly tested side effect of non-ergot agonists. Patients may develop compulsive behaviors such as pathological gambling, hypersexuality, binge eating, or compulsive shopping.
*   **Psychiatric Disturbances:** Hallucinations (especially visual), confusion, delirium, and psychosis. These are more common in the elderly and occur more frequently than with Levodopa.
*   **Somnolence and "Sleep Attacks":** Sudden, overwhelming urges to sleep during daytime activities without warning, posing a severe hazard while driving.

**Peripheral Effects:**
*   **Orthostatic Hypotension:** Dizziness and fainting upon standing due to peripheral vasodilation.
*   **Gastrointestinal:** Nausea, vomiting, and anorexia.
*   **Peripheral Edema:** Particularly ankle edema.

**Ergot-Specific Effects (Bromocriptine):**
*   **Fibrotic Complications:** Chronic use is associated with pulmonary fibrosis, pleural fibrosis, retroperitoneal fibrosis, and cardiac valve fibrosis. 
*   **Vasospastic Effects:** Peripheral vasospasm (which can worsen peripheral vascular disease) and [[erythromelalgia]]. 

#### Mnemonics for Dopamine Agonists

> **Mnemonic for Dopamine Agonist Side Effects:** **"CHOP"**
> *   **C**ompulsive behaviors (Impulse control disorders like gambling/hypersexuality)
> *   **H**allucinations & **H**ypotension (Orthostatic)
> *   **O**verwhelming sleepiness (Sleep attacks)
> *   **P**eripheral edema

> **Mnemonic for Non-Ergot Dopamine Agonists:** **"PARR"**
> *   **P**ramipexole
> *   **A**pomorphine
> *   **R**opinirole
> *   **R**otigotine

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
