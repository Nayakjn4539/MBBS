---
status: pending
tags: []
subject: Pharmacology
topic: Antiepileptics
up: 418
---

# Sodium valproate

### Sodium Valproate / Valproic Acid

**Overview and Chemistry**
Sodium valproate and valproic acid are simple monocarboxylic acid derivatives. All of the available salt forms (including divalproex sodium, which is a combination of both) are equivalent in their clinical efficacy. It is classified as a broad-spectrum antiepileptic drug effective against a wide variety of seizure types.

> [!warning] Diagram Alert
> flowchart showing multiple mechanisms of action of sodium valproate including sodium channels calcium channels and gaba synthesis and degradation

### Mechanism of Action
Sodium valproate exerts its antiseizure activity through multiple distinct mechanisms across the [[central nervous system]]:
*   **Sodium Channel Blockade:** It blocks voltage-gated, use-dependent [[Ion channels and pores|sodium channels]] by prolonging their inactivated state, which prevents the generation of repetitive action potentials.
*   **Enhancement of GABA Activity:** It increases the brain levels of the inhibitory neurotransmitter [[gamma-aminobutyric acid]] (GABA) through two pathways:
    *   *Increased Synthesis:* It stimulates glutamic acid decarboxylase.
    *   *Decreased Degradation:* It inhibits GABA transaminase and succinic semialdehyde dehydrogenase.
*   **Calcium Channel Inhibition:** It produces a small reduction of T-type calcium currents, which is primarily responsible for its efficacy against [[absence seizures]].
*   **Decreased Excitatory Transmission:** It reduces the release of the excitatory neurotransmitter glutamate in the brain.
*   **Epigenetic Modulation:** It acts as a potent inhibitor of histone deacetylase, which modulates gene expression and may contribute to its antiseizure activity.

### Pharmacokinetics
*   **Absorption:** Rapid and complete after oral administration, with peak plasma concentrations occurring in 1 to 4 hours (absorption may be delayed by food or enteric-coated formulations). 
*   **Distribution:** The apparent [[volume of distribution]] is approximately 0.2 L/kg. It is highly bound to plasma proteins (~90%), but this binding is non-linear; as the total drug concentration increases above 30 to 50 Î¼g/mL, the binding sites on [[Albumin|plasma albumin]] become saturated, leading to an increased fraction of free drug.
*   **Metabolism & Excretion:** It is extensively metabolized in the liver and acts as an inhibitor of multiple hepatic metabolic processes, including the CYP2C9 and UGT systems, as well as epoxide hydrolase. It has a half-life of roughly 14 Â± 3 hours. 
*   **Therapeutic Range:** The therapeutic plasma drug concentration is generally between 30 to 100 Î¼g/mL (some references note 50-150 Î¼g/mL). 

### Clinical Indications
**1. [[Epilepsy]]**
It is a first-line agent and the drug of choice (DOC) for a wide range of generalized and focal seizures:
*   Generalized tonic-clonic seizures (GTCS)
*   [[Myoclonic seizures]] (Drug of choice)
*   Absence seizures (including atypical absence)
*   [[Atonic seizures]], clonic seizures, and tonic seizures
*   Focal seizures (partial seizures)
*   Lennox-Gastaut syndrome and infantile spasms

**2. Psychiatric Disorders**
*   [[Bipolar disorder]]: Used as a mood stabilizer; it is the drug of choice for acute mania in patients classified as "rapid cyclers" (those with â‰¥ 4 episodes of mania/depression per year).

**3. Neurological Disorders**
*   Used for migraine prophylaxis.

### Adverse Effects & Toxicity
> **Mnemonic:** **VALPROIC**
> *   **V** - [[Vomiting]] & Nausea
> *   **A** - [[Alopecia Areata|Alopecia]] (hair thinning/loss, usually temporary)
> *   **L** - Liver toxicity (rare but severe hepatotoxicity; use in children < 2 years is highly discouraged due to elevated risk)
> *   **P** - [[Acute Pancreatitis|Pancreatitis]] & Polycystic ovarian disease (PCOS risk on chronic therapy in young females)
> *   **R** - Rash
> *   **O** - [[Obesity]] / Weight gain (due to appetite stimulation)
> *   **I** - Increase in ammonia ([[Hyperammonemia]])
> *   **C** - L-Carnitine is the specific antidote for its hepatotoxicity and hyperammonemia

**Other Notable Effects:**
*   Dose-related tremor.
*   Easy bruising and menstrual irregularities (e.g., amenorrhea).
*   **Teratogenicity:** Highly teratogenic. It strongly increases the risk of [[neural tube defects]] (e.g., spina bifida). Furthermore, exposure during pregnancy has a detrimental effect on the cognitive abilities of the child. Its use should be aggressively avoided in women of childbearing potential.

### Drug Interactions
*   **Enzyme Inhibition:** Unlike most antiepileptics which are enzyme inducers, sodium valproate is a potent **enzyme inhibitor**. 
*   It inhibits the metabolism of [[phenytoin]], phenobarbital, carbamazepine epoxide, and [[lamotrigine]], increasing their plasma levels and risk of toxicity. 
*   **Protein Displacement:** High molar concentrations of valproate displace phenytoin from plasma albumin, exacerbating phenytoin toxicity when given concomitantly.
*   **Interactions with other drugs:** [[Aspirin#Aspirin|Aspirin]] can displace sodium valproate from its binding sites and inhibit its metabolism. 
*   *Note:* It does **not** interfere with the hormonal components of the oral contraceptive pill.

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
