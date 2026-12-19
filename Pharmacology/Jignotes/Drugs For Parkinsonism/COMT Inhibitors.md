---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Parkinsonism
up: 438
---

# COMT Inhibitors

### COMT Inhibitors in the Management of [[Parkinson's Disease]]

Catechol-O-methyltransferase (Catechol-O-Methyltransferase) inhibitors are a crucial class of pharmacological agents used as adjunctive therapy in the management of Parkinson's disease. They are administered strictly in combination with [[Dopamine Precursor - Levodopa|Levodopa]] to enhance its availability and prolong its therapeutic effects.

#### Key Drugs in the Class
The primary medications in this class share the common suffix **-capone**:
*   Entacapone
*   Tolcapone
*   Opicapone

**Mnemonic:** 
To remember the drug class and its suffix: **"Al *Capone* *inhibits* the cops from doing their job, just like *-capone* drugs *inhibit* COMT."**

---

### Mechanism of Action

To understand the action of COMT inhibitors, one must first understand the metabolic fate of exogenously administered Levodopa.

1.  **Normal Peripheral Metabolism:** When Levodopa is administered, it is rapidly metabolized in the peripheral circulation by two main enzymes: Aromatic L-amino acid decarboxylase (AADC) and Catechol-O-methyltransferase (COMT).
2.  **Effect of Carbidopa:** The standard therapy for Parkinson's disease involves co-administering Levodopa with Carbidopa (an AADC inhibitor). By blocking AADC, the peripheral conversion of Levodopa to Dopamine is prevented.
3.  **The Shift to the COMT Pathway:** With AADC blocked, the peripheral metabolism of Levodopa shifts heavily towards the COMT pathway, which converts it into the inactive metabolite 3-O-methyldopa. 
4.  **Action of COMT Inhibitors:** COMT inhibitors selectively block the O-methylation of Levodopa into 3-O-methyldopa.
5.  **Therapeutic Result:** By inhibiting this degradation, the fraction of unmetabolized Levodopa available to cross the Blood-Brain Barrier into the [[central nervous system]] is significantly increased. 

> [!warning] Diagram Alert
> flowchart showing the peripheral and central metabolism of levodopa and the specific blockade sites of carbidopa and comt inhibitors

#### Sites of Action
There is a distinct difference in the anatomical sites where these drugs act:
*   **Entacapone & Opicapone:** Act primarily in the peripheral circulation to block Levodopa degradation.
*   **Tolcapone:** Highly lipid-soluble, allowing it to act in both the peripheral circulation and the central nervous system (CNS).

---

### Therapeutic Uses

COMT inhibitors are never used as monotherapy; they exhibit no therapeutic benefit for Parkinson's disease on their own. They are strictly utilized as add-on therapies:
*   **Adjunct to Levodopa/Carbidopa:** Used to improve the clinical efficacy of Levodopa.
*   **Management of Motor Fluctuations:** Specifically indicated as a "rescue therapy" for the debilitating "on-off" phenomenon and "wearing off" fluctuations that develop after several years of Levodopa therapy. 
*   **Fixed-Dose Combinations:** A highly convenient formulation combining Levodopa, Carbidopa, and Entacapone in a single tablet is available to increase patient compliance and simplify dosing.

---

### Comparison of Major COMT Inhibitors

| Feature | Entacapone | Tolcapone |
| :--- | :--- | :--- |
| **Site of Action** | Periphery only | Periphery and CNS |
| **Duration of Action** | Short (administered with each dose of Levodopa) | Long (dosed less frequently) |
| **Hepatotoxicity Risk** | Low/None | High (can cause fatal hepatic failure) |
| **Clinical Preference** | First-line COMT inhibitor | Reserved for patients refractory to other therapies |

---

### Adverse Effects

The adverse effects of COMT inhibitors generally fall into two categories: those related to exaggerated dopaminergic tone and drug-specific toxicities.

#### 1. Dopaminergic Side Effects
Because these drugs increase the central availability of Levodopa, they consequently increase Dopamine levels, leading to amplified dopaminergic side effects:
*   **Dyskinesias:** Abnormal, involuntary movements (worsened by adding the inhibitor).
*   **Gastrointestinal:** Severe nausea and vomiting.
*   **Cardiovascular:** Orthostatic hypotension.
*   **Psychiatric:** Psychosis, hallucinations, confusion, and agitation (due to excessive $D_2$ receptor stimulation in the mesolimbic system).

*Note: If prominent dopaminergic side effects like Dyskinesias occur when initiating a COMT inhibitor, the dose of Levodopa must usually be reduced.*

#### 2. Drug-Specific Side Effects
*   **Hepatotoxicity:** Tolcapone is associated with a risk of fulminant, potentially fatal liver failure. Strict monitoring of liver enzymes ([[Liver function tests]]) is mandatory if this drug is prescribed. 
*   **Urine Discoloration:** Entacapone can cause a harmless brownish-orange discoloration of the urine, which patients should be warned about to prevent unnecessary anxiety. 

---

### Important Drug Interactions

*   **Monoamine oxidase inhibitors (MAOIs):** Concurrent use of COMT inhibitors with non-selective MAOIs is strictly contraindicated. Both classes prevent the degradation of catecholamines (including Dopamine, [[Norepinephrine]], and [[Epinephrine]]). Concomitant use can lead to a massive accumulation of these neurotransmitters, risking a potentially fatal Hypertensive crisis.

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
