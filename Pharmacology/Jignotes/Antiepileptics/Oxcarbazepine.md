---
status: pending
tags: []
subject: Pharmacology
topic: Antiepileptics
up: 416
---

# Oxcarbazepine

Oxcarbazepine is a keto analogue of [[carbamazepine]] and functions as a prodrug in the human body. It is primarily utilized in the management of specific epilepsy syndromes and is designed to provide similar efficacy to carbamazepine but with an improved safety and tolerability profile.

#### Mechanism of Action
*   Oxcarbazepine primarily acts by blocking voltage-gated sodium channels.
*   It enhances the fast inactivation of these channels, which inhibits the generation of repetitive [[Action Potential|action potentials]] in the epileptic focus and prevents the spread of seizure activity.
*   Additionally, it is thought to modulate [[Methods of Transport Across cell Membrane|calcium channels]] to exert its full anticonvulsant activity.

#### Pharmacokinetics and Metabolism
*   **Prodrug Conversion:** Oxcarbazepine is rapidly reduced in the body to its active form, the 10-monohydroxy metabolite (MHD).
*   **Active Metabolite:** MHD is responsible for the primary anticonvulsant activity. The parent drug is quickly inactivated by glucuronide conjugation and is eliminated via [[Excretion of Drugs#Renal Excretion|renal excretion]] with a very short half-life of 1 to 2 hours, whereas the active MHD has a longer duration of action.
*   **Metabolic Advantage:** Unlike carbamazepine, oxcarbazepine is *not* oxidized to an epoxide metabolite. This bypassing of the epoxide pathway avoids the toxic effects associated with the epoxide intermediate.
*   **Enzyme Induction:** It is a weak enzyme inducer and a less potent inducer of the CYP3A4 isoenzyme and UGT (uridine diphosphate-glucuronosyltransferase) compared to carbamazepine. Therefore, it displays less autoinduction of its own metabolism and causes fewer [[drug interactions]].

> [!warning] Diagram Alert
> flowchart showing the metabolic pathways of oxcarbazepine converting to the 10-monohydroxy metabolite and bypassing the toxic epoxide intermediate formed by carbamazepine

#### Clinical Indications
*   **Focal Seizures (Partial-Onset Seizures):** Approved for use as monotherapy or adjunctive therapy in adults and children (specifically, ages 4 to 16 for monotherapy, and 2 years and older for adjunctive therapy).
*   **Generalized Tonic-Clonic Seizures (GTCS):** It is also effective for these types of generalized seizures.

#### Adverse Effects
*   **Neurological/CNS:** Common effects include headache, [[sedation]], dizziness, [[vertigo]], ataxia, and [[diplopia]].
*   **Gastrointestinal:** Nausea is a frequently reported side effect.
*   **Electrolyte Imbalance:** The most significant limiting adverse effect is [[hyponatremia]], which is notably more frequent than with carbamazepine. This particularly limits its use in the elderly population.
*   **Dermatological/Hypersensitivity:** Skin rash may occur, although there is a lower overall incidence of [[Hypersensitivity#Hypersensitivity Reactions|hypersensitivity reactions]] compared to carbamazepine.
*   **Hepatotoxicity:** The risk of [[Alcohol Toxicity|hepatotoxicity]] is estimated to be substantially lower than that of carbamazepine.

#### Dosage
*   The maximum daily dose for adults can reach up to 2000 mg daily in divided doses.
*   Dose-to-dose, oxcarbazepine is about 1.5 times less potent than carbamazepine, generally requiring higher milligram doses to achieve the same clinical effect.

#### Comparison: Oxcarbazepine vs. Carbamazepine

| Feature | Oxcarbazepine | Carbamazepine |
| :--- | :--- | :--- |
| **Active Molecule** | 10-monohydroxy metabolite (MHD) | Parent drug and epoxide metabolite |
| **Epoxide Formation** | No | Yes (strongly associated with toxicity) |
| **Enzyme Induction** | Weak (less autoinduction) | Strong (strong autoinduction) |
| **Drug Interactions** | Fewer | Multiple |
| **Hyponatremia Risk** | Higher | Lower |
| **Hypersensitivity Risk** | Lower | Higher |
| **Potency** | Lower (requires higher doses) | Higher |

#### Mnemonic to Remember Oxcarbazepine

**"OXCARB"**
*   **O**utstanding for focal seizures
*   **X**-tra risk of hyponatremia (especially watch the elderly!)
*   **C**hannels blocked (voltage-gated sodium channels & calcium channels)
*   **A**ctive 10-monohydroxy metabolite (MHD)
*   **R**educed drug interactions (weak CYP3A4 inducer)
*   **B**etter safety profile (no toxic epoxide metabolite)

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
