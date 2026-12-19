---
status: pending
tags: []
subject: Pharmacology
topic: Antiepileptics
up: 423
---

# Topiramate

Topiramate is a broad-spectrum, sulfamate-substituted monosaccharide derivative used primarily as an antiepileptic drug (AED). Due to its pleiotropic mechanisms of action, it is effective in suppressing various types of [[seizures]] and is utilized in several non-epileptic conditions. 

#### Mechanism of Action
Topiramate uniquely exhibits a multi-targeted pharmacological profile, making it a highly effective broad-spectrum agent. It reduces the spread of abnormal electrical discharges in the [[central nervous system]] through the following mechanisms:

*   **Sodium Channel Blockade:** It blocks voltage-gated [[Ion channels and pores|sodium channels]] by prolonging their inactivated state, preventing repetitive neuronal firing.
*   **Glutamate Antagonism:** It selectively acts as an antagonist at AMPA receptors and kainate receptors, thereby reducing excitatory glutamate transmission.
*   **GABA Enhancement:** It binds to a distinct allosteric site on GABAA receptors, enhancing the inhibitory frequency of chloride channels opening mediated by [[gamma-aminobutyric acid]].
*   **Calcium Channel Inhibition:** It reduces high-voltage activated calcium currents (L-type).
*   **Potassium Channel Activation:** It activates hyperpolarizing potassium channels.
*   **Enzyme Inhibition:** It acts as a weak inhibitor of the carbonic anhydrase enzyme, contributing to both its efficacy and certain adverse effects.

> [!warning] Diagram Alert
> Flowchart illustrating the multiple mechanisms of action of topiramate at the synaptic cleft, including sodium channel blockade, AMPA antagonism, and GABA enhancement

#### Pharmacokinetics
The pharmacokinetic profile of topiramate is relatively predictable and allows for straightforward clinical dosing. 

| Parameter | Characteristic |
| :--- | :--- |
| **Absorption** | Rapidly and well-absorbed following oral administration. |
| **Protein Binding** | Low (plasma protein binding is approximately 15%). |
| **Metabolism** | Undergoes minimal hepatic metabolism. It is a mild inhibitor of CYP2C19. |
| **Elimination** | Predominantly eliminated unchanged via the kidneys in the urine. |
| **Half-life** | 20 to 24 hours (allows for once or twice daily dosing). |

*Clinical Note on Drug Interactions:* Co-administration of strong enzyme-inducing AEDs (such as [[phenytoin]] or [[carbamazepine]]) increases the clearance of topiramate, significantly reducing its serum concentrations and requiring dosage adjustments. 

#### Clinical Indications
Topiramate is classified as a broad-spectrum AED but has expanded utility in various neurological disorders and psychiatric disorders.

##### 1. Epilepsy
*   **Focal seizures (Partial-onset seizures):** Used as monotherapy or adjunctive therapy.
*   **Generalized tonic-clonic seizures (GTCS):** Highly effective as a primary or add-on agent.
*   **Lennox-Gastaut syndrome:** Approved as adjunctive therapy for the severe, mixed seizure patterns associated with this syndrome.
*   **[[Absence seizures]] and [[Myoclonic seizures]]:** Serves as an alternative or add-on treatment.

##### 2. Non-Epileptic Uses
*   **Migraine prophylaxis:** FDA-approved for the prevention of migraine headaches (reduces frequency and severity).
*   **[[Obesity]]:** Causes significant weight loss (often formulated in a fixed-dose combination with phentermine for chronic weight management).
*   **Off-label uses:** Alcohol dependence (reduces cravings), essential tremor, and [[bipolar disorder]].

#### Adverse Effects
The side effect profile of topiramate is heavily influenced by its systemic mechanisms, particularly carbonic anhydrase inhibition and CNS depression. 

*   **Neurologic/Cognitive:** 
    *   Somnolence, dizziness, ataxia, and fatigue.
    *   **Cognitive dysfunction:** Notably causes psychomotor slowing, poor concentration, and prominent **word-finding difficulties** (expressive [[aphasia]]).
*   **Renal/Metabolic:**
    *   **Renal calculi (Kidney stones):** Occurs due to carbonic anhydrase inhibition, which decreases urinary citrate and increases urinary pH. 
    *   **[[Metabolic acidosis]]:** Non-anion gap acidosis resulting from renal bicarbonate loss.
    *   Weight loss and anorexia.
*   **Ophthalmic:** 
    *   Acute [[myopia]] and secondary angle-closure glaucoma (requires immediate drug discontinuation).
*   **Autonomic:**
    *   **Oligohidrosis** (decreased sweating), which can lead to life-threatening [[hyperthermia]], particularly in children during hot weather or exercise.
*   **Teratogenicity:**
    *   Increased risk of congenital malformations, specifically cleft lip and cleft palate, when used during pregnancy. 

#### Mnemonic for Topiramate Adverse Effects and Uses
Remember the acronym **TOPIRAMATE**:

*   **T** - **T**iredness (Somnolence)
*   **O** - **O**ligohidrosis (Decreased sweating) / **O**besity treatment
*   **P** - **P**aresthesias
*   **I** - **I**mpaired cognition (Word-finding difficulty)
*   **R** - **R**enal stones (Nephrolithiasis)
*   **A** - **A**cidosis (Metabolic acidosis) / **A**ngle-closure glaucoma
*   **M** - **M**igraine prophylaxis 
*   **A** - **A**MPA/kainate receptor antagonist
*   **T** - **T**eratogenic (Cleft palate)
*   **E** - **E**xtra weight loss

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
