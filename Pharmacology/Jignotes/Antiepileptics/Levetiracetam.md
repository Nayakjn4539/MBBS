---
status: pending
tags: []
subject: Pharmacology
topic: Antiepileptics
up: 421
---

# Levetiracetam

Levetiracetam is a unique, broad-spectrum antiepileptic drug (AED) utilized widely due to its highly favorable pharmacokinetic profile, efficacy across multiple seizure types, and minimal [[drug interactions]].

#### Mechanism of Action

The precise mechanism of action of levetiracetam is entirely distinct from classical antiseizure medications (which typically target sodium channels, calcium channels, or GABA receptors).

- **Primary Target:** It binds selectively to synaptic vesicle protein 2A (SV2A), a membrane glycoprotein found on synaptic vesicles.
- **Neurotransmitter Modulation:** By binding to SV2A, it modulates the synaptic release of excitatory and inhibitory neurotransmitters, notably glutamate and [[gamma-aminobutyric acid]] (GABA) across the [[synaptic cleft]].
- **Secondary Actions:** It also partially inhibits N-type calcium channels, which may subsequently restrict intracellular calcium release and dampen excessive neuronal firing.

> [!warning] Diagram Alert
> Flowchart demonstrating the binding of Levetiracetam to SV2A on synaptic vesicles, leading to the modulation of Glutamate and GABA release into the synaptic cleft

#### Clinical Indications

Levetiracetam possesses a broad spectrum of antiseizure activity and is effective in both adults and children.

- **Focal Seizures (Partial Seizures):** Used as monotherapy or adjunctive therapy for refractory focal seizures with or without secondary generalization.
- **Generalized Tonic-Clonic Seizures (GTCS):** Highly effective as an adjunctive treatment.
- **[[Myoclonic Seizures]]:** Specifically indicated for adjunctive therapy in juvenile myoclonic epilepsy.
- **[[Absence Seizures]]:** Occasionally used as a second-line adjunctive drug.

#### Pharmacokinetics

The pharmacokinetic profile of levetiracetam is considered nearly ideal for an antiepileptic drug, making it highly favorable for patients taking multiple medications.

| Pharmacokinetic Parameter | Characteristics                                                                                                                                                                                                                       |
| :------------------------ | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **Absorption**            | Completely and rapidly absorbed after oral administration.                                                                                                                                                                        |
| **Protein Binding**       | Very low plasma protein binding, preventing displacement interactions.                                                                                                                                                        |
| **Metabolism**            | Not metabolized by the [[cytochrome P450]] (CYP) enzyme system. It does not induce or inhibit CYP enzymes, making it free of significant pharmacokinetic drug interactions. Undergoes partial hydrolysis in the blood. |
| **Excretion**             | More than 90% is eliminated renally, mostly as unchanged drug in the urine. Requires dosage adjustments in renal dysfunction.                                                                                      |
| **Half-life (tÂ½)**        | Approximately 6-8 hours.                                                                                                                                                                                                       |

#### Dosage and Administration

- **Adults:** Initial dose is typically 500 mg twice daily (BD), which can be gradually increased up to 1000 mg twice daily. The maximum daily dose is 3000 mg.
- **Pediatrics (4-15 years):** 10-30 mg/kg/day. It is generally not approved for use in children under 4 years of age for certain indications.
- _Note:_ Discontinuation should be gradual (tapered over weeks or months) to avoid precipitating [[Treatment of Epilepsies#Status Epilepticus|status epilepticus]] or withdrawal seizures.

#### Adverse Effects

While generally well-tolerated, levetiracetam is particularly notorious for causing psychiatric and behavioral side effects.

- **[[Central Nervous System]] (CNS):** [[Sedation]], dizziness, headache, fatigue, and weakness. Driving and operating machinery may be impaired.
- **Behavioral and Psychiatric Symptoms:** Patients may experience irritability, aggression, agitation, mood lability, and rarely psychosis or behavioral changes. If severe aggression or irritability occurs, tapering and discontinuation of the drug is advised.
- **Other Effects:** Increased susceptibility to infections.

> **Mnemonic for Levetiracetam (LEVET):**
>
> - **L**ow drug interactions (No CYP450 metabolism)
> - **E**xcreted by kidneys (adjust in renal failure)
> - **V**esicular protein binding (SV2A)
> - **E**motional changes (irritability, aggression, mood lability)
> - **T**onic-clonic, focal, and myoclonic seizures (Broad spectrum)

---


---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
