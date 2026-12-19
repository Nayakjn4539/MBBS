---
status: pending
tags: []
subject: Pharmacology
topic: Antiepileptics
up: 426
---

# Vigabatrin

#### Mechanism of Action
*   **Target Enzyme:** Vigabatrin acts as an irreversible inhibitor of GABA transaminase (GABA-T).
*   **Function:** GABA-T is the key enzyme responsible for the metabolism and degradation of [[gamma-aminobutyric acid]] (GABA) within the [[central nervous system]]. 
*   **Result:** By irreversibly inhibiting this enzyme, vigabatrin significantly increases GABA activity and accumulates GABA levels in the brain, potentiating inhibitory neurotransmission and suppressing seizure activity.

> [!warning] Diagram Alert
> Flowchart illustrating the synaptic cleft showing Vigabatrin irreversibly blocking GABA transaminase, leading to the accumulation of GABA vesicles and enhanced binding to postsynaptic GABA receptors

#### Pharmacokinetics
*   **Duration of Action:** Although vigabatrin has a relatively short plasma half-life, its pharmacological effect is long-lasting because the [[Mechanism of Drug Action - Enzynmes|enzyme inhibition]] is irreversible. The restoration of GABA-T activity requires the synthesis of new enzyme molecules.

#### Clinical Indications
Vigabatrin is generally reserved for specific, hard-to-treat conditions due to its toxicity profile.
*   **Infantile Spasms:** It is the drug of choice for infantile spasms specifically in patients with concurrent [[tuberous sclerosis]]. *(Note: For infantile spasms without tuberous sclerosis, [[adrenocorticotropic hormone]] or ACTH is the preferred treatment).*
*   **Refractory Epilepsy:** Approved as an adjunctive therapy for refractory focal seizures (specifically those with impaired awareness) in adults who have inadequately responded to several alternative treatments.

#### Adverse Effects and Toxicity
The use of vigabatrin is heavily restricted due to its distinct and severe side effect profile:

| Category | Specific Adverse Effects |
| :--- | :--- |
| **Ophthalmic** | **Visual field loss** (or visual field contraction) is the most characteristic and severe adverse effect, occurring in 30% or more of patients. This visual defect can range from mild to severe and is often irreversible. |
| **Neurological / Psychiatric** | [[Sedation]], dizziness, and confusion. <br> It may also cause prominent behavioural changes, mood changes, and occasionally psychosis. |

#### Prescribing Restrictions
*   **REMS Program:** Because of the high risk of permanent visual field loss, vigabatrin is only available through a restricted distribution program known as the REMS (Risk Evaluation and Mitigation Strategies) program. Both physicians and pharmacies must participate in this program to prescribe and dispense the medication. 

#### Mnemonic for Vigabatrin
To easily remember the key high-yield facts for exams, use the mnemonic **VIGA**:
*   **V** - **Visual field loss** (major dose-limiting, irreversible side effect)
*   **I** - **Irreversible inhibitor** of GABA-T
*   **G** - **GABA transaminase** is the target enzyme
*   **A** - **Against** infantile spasms (especially in tuberous sclerosis)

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
