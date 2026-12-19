---
status: pending
tags: []
subject: Pharmacology
topic: Antiepileptics
up: 419
---

# Lamotrigine

**Lamotrigine** is a broad-spectrum antiepileptic drug (AED) utilized for a wide variety of seizure types and mood disorders. 

#### Mechanism of Action
Lamotrigine has multiple mechanisms of action that favor neuronal inhibition over excitation:
1. **Sodium Channel Blockade:** It blocks voltage-gated [[Ion channels and pores|sodium channels]] by selectively binding to the channel in the fast-inactivated state, thereby slowing its rate of recovery and inhibiting the generation of repetitive action potentials.
2. **Calcium Channel Blockade:** It blocks high-voltage-dependent [[Methods of Transport Across cell Membrane|calcium channels]].
3. **Inhibition of Excitatory Neurotransmission:** By acting on these ion channels, it decreases the presynaptic release of excitatory neurotransmitters, specifically inhibiting glutamate release.
4. **Other Targets:** It also exhibits mild inhibitory action against dihydrofolate reductase (DHFR) and 5-HT3 receptors.

> [!warning] Diagram Alert
> flowchart showing lamotrigine blocking presynaptic sodium and calcium channels leading to a decrease in the release of the excitatory neurotransmitter glutamate into the synaptic cleft

#### Clinical Uses
Because of its broad spectrum of activity, lamotrigine is highly versatile:
*   **[[Epilepsy]]:** Effective as monotherapy or adjunctive therapy for focal seizures (partial-onset), generalized tonic-clonic seizures (GTCS), and [[absence seizures]]. It is also highly effective for generalized seizures associated with Lennox-Gastaut syndrome.
*   **[[Bipolar Disorder]]:** Used as a maintenance therapy and is particularly effective against the depressive phase of bipolar affective disorder.
*   **Neuropathic Pain:** Has proven efficacy in the management of chronic neuropathic pain. 
*   **Pregnancy:** It is considered one of the safest antiepileptics during pregnancy (least teratogenic) and is the drug of choice for juvenile myoclonic epilepsy in pregnant women.

#### Pharmacokinetics
*   **Absorption & Distribution:** Rapidly and completely absorbed orally with low plasma protein binding (approx. 56%).
*   **Metabolism:** Primarily metabolized in the liver via glucuronidation specifically through the UGT1A4 pathway into the inactive 2-N-glucuronide metabolite.
*   **Half-life:** Ranges broadly from 12 to 60 hours, heavily dependent on concurrent medications. 

#### Important Drug Interactions
Lamotrigine is highly susceptible to pharmacokinetic alterations when co-administered with other medications that affect liver enzymes:

| Interacting Agent | Pharmacokinetic Effect | Clinical Implication & Management |
| :--- | :--- | :--- |
| **Valproic acid / Divalproex** | Potent inhibitor of UGT enzymes. Significantly *decreases* lamotrigine clearance. | Doubles the half-life of lamotrigine, sharply increasing the risk of severe skin rash (SJS). **Lamotrigine dose must be drastically reduced** and titrated very slowly. |
| **[[Carbamazepine]], [[Phenytoin]], Phenobarbital** | General enzyme inducers. *Increase* lamotrigine clearance. | Lowers lamotrigine plasma concentrations. **Lamotrigine dose must be increased** to maintain seizure control. |
| **Pregnancy** | Alters pharmacokinetics (increases clearance). | As pregnancy progresses, patients require increased dosages to maintain adequate blood concentrations and seizure control. |

#### Adverse Effects
*   **Dermatological Emergencies:** The most dreaded idiosyncratic reaction is a severe skin rash that can rapidly progress to life-threatening conditions like **[[Stevens-Johnson syndrome]] (SJS)** or [[toxic epidermal necrolysis]]. *Slow dosage titration is strictly necessary to mitigate this risk, especially when valproate is concurrently used.*
*   **Neurological & Psychiatric:** Frequently causes dose-escalation related dizziness, drowsiness, ataxia, [[diplopia]] (double vision), insomnia, and headache. Can also cause irritability and behavioral disturbances.
*   **Gastrointestinal:** Nausea and vomiting during dose escalation.

#### Mnemonic for Lamotrigine
To remember the key features, use the mnemonic **LAMO**:
*   **L** - **L**ennox-Gastaut Syndrome & **L**east teratogenic (safe in pregnancy)
*   **A** - **A**taxia & **A**ll seizure types (Broad-spectrum)
*   **M** - **M**aculopapular rash (Watch out for Stevens-Johnson Syndrome!)
*   **O** - **O**ther drug interactions dictate dosing (Valproate inhibits, Phenytoin/Carbamazepine induce)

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
