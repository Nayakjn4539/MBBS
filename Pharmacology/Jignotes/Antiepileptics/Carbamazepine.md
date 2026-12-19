---
status: pending
tags: []
subject: Pharmacology
topic: Antiepileptics
up: 415
---

# Carbamazepine

Carbamazepine is a broad-spectrum antiepileptic drug (AED) belonging to the iminostilbene class. It is a highly effective and widely prescribed agent, primarily utilized for specific seizure disorders, neuropathic pain, and psychiatric conditions.

#### Mechanism of Action

The exact antiepileptic activity of carbamazepine relies on the modification of ion channels and neurotransmission to favor neuronal inhibition.

- **Sodium Channel Blockade:** It primarily binds to voltage-gated [[Ion channels and pores|sodium channels]] (Na+ channels) in their inactive state.
- **Prolonged Inactivation:** By slowing the rate of recovery of these channels from the inactivated state, it limits the high-frequency repetitive firing of [[Action Potential|action potentials]] in the epileptic focus and prevents the spread of seizure activity.
- **Neurotransmitter Modulation:** The stabilization of the neuronal membrane secondarily leads to a reduction in the presynaptic release of excitatory neurotransmitters, notably glutamate.

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of action of Carbamazepine on voltage-gated sodium channels, illustrating the prolonged inactive state and subsequent decrease in excitatory glutamate release

#### Pharmacokinetics

| Parameter             | Description                                                                                                                                                                                                                                          |
| :-------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Absorption**        | Oral absorption is slow, variable, but almost complete.                                                                                                                                                                                      |
| **Metabolism**        | Extensive hepatic metabolism via the cytochrome P450 system.                                                                                                                                                                            |
| **Active Metabolite** | Converted into an active metabolite, 10,11-epoxycarbamazepine (or carbamazepine-10,11-epoxide), which possesses intrinsic anticonvulsant activity and contributes to side effects.                                               |
| **Autoinduction**     | It is a potent inducer of its own metabolism (**autoinduction**). The half-life initially ranges from 25 to 65 hours but decreases to 12 to 17 hours after several weeks of continuous therapy. Dose titration is required. |
| **Enzyme Induction**  | Strong inducer of CYP1A2, CYP2C, CYP3A4, and uridine 5'-diphospho-glucuronosyltransferase (UGT).                                                                                                                        |

#### Therapeutic Uses

- **[[Epilepsy]]:**
  - First-line drug for the treatment of focal seizures (both aware and impaired awareness) and generalized tonic-clonic seizures (GTCS).
  - _Contraindication:_ It can exacerbate or precipitate [[absence seizures]] and [[myoclonic seizures]] and thus should be strictly avoided in these conditions.
- **Neuropathic Pain:** Drug of choice for [[trigeminal neuralgia]] and glossopharyngeal neuralgia, where it interrupts the temporal summation of afferent pain impulses.
- **Psychiatry:** Used in the management of [[bipolar disorder]] (acute mania and prophylaxis), frequently as an alternative for patients who are rapid cyclers or unresponsive to [[lithium]].
- **Endocrinology:** Due to its partial [[antidiuretic hormone]] (ADH)-like action, it has been used off-label to treat [[diabetes insipidus]].

#### Adverse Effects

Carbamazepine therapy requires monitoring due to its narrow therapeutic index and potential for multi-systemic toxicity. Peak dose-related side effects can be mitigated by utilizing sustained-release or controlled-release formulations.

| System                            | Specific Adverse Effects                                                                                                                                                                                                                                                                                          |
| :-------------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Central Nervous System**        | [[Diplopia]] (double vision), ataxia, dizziness, headache, somnolence, and [[nystagmus]].                                                                                                                                                                                                |
| **Gastrointestinal**              | Nausea and vomiting.                                                                                                                                                                                                                                                                                 |
| **Dermatologic/Hypersensitivity** | Skin rashes, [[erythema multiforme]]. Life-threatening reactions include [[Stevens-Johnson syndrome]] (SJS) and [[toxic epidermal necrolysis]] (TEN). _Note:_ High risk in Asian populations carrying the HLA-B1502 allele; genetic screening is recommended prior to initiation. |
| **Hematologic**                   | Reversible mild [[leukopenia]] is common. Rare but severe dyscrasias include [[agranulocytosis]] and [[aplastic anemia]].                                                                                                                                                                           |
| **Fluid and Electrolytes**        | Mild [[hyponatremia]] and fluid retention due to enhanced ADH action (syndrome of inappropriate antidiuretic hormone secretion or SIADH), most notably causing confusion and edema in the elderly.                                                                                                |
| **Teratogenicity**                | Increased frequency of congenital malformations, particularly [[neural tube defects]] (e.g., [[Neural Tube defects\|spina bifida]]) and craniofacial anomalies.                                                                                                                                                                |

#### Drug Interactions

Due to its robust induction of hepatic enzymes, carbamazepine is heavily involved in clinically significant drug-drug interactions.

- **Decreases the efficacy of other drugs:** Induces the accelerated clearance of [[oral contraceptives]] (leading to contraceptive failure), valproic acid, [[phenytoin]], haloperidol, [[Topical and Systemic Corticosteroids|corticosteroids]], and [[Warfarin Sodium\|warfarin]].
- **Drugs causing Carbamazepine Toxicity:** Metabolism of carbamazepine is inhibited by [[erythromycin]], [[isoniazid]], [[cimetidine]], [[fluoxetine]], diltiazem, and verapamil. Concurrent administration leads to toxic elevations in carbamazepine plasma levels.

#### High-Yield Mnemonics

**Mnemonic for Uses and Properties: "A to H of hot antiepileptic Carbamazepine"**

- **A** - Autoinduction
- **B** - Bipolar mood disorder
- **C** - Chronic neuropathic pain (Trigeminal neuralgia)
- **D** - anti-Diuretic effect
- **E** - Enzyme inducer
- **F** - Focal onset seizures
- **G** - Generalized tonic-clonic seizures
- **H** - Hemifacial spasm / HLA-B1502 association

**Mnemonic for Adverse Effects: "HEADS"**

- **H** - Hyponatremia (due to SIADH, especially in elderly)
- **E** - [[Pulmonary Eosinophilia|Eosinophilia]] / Erythema multiforme
- **A** - Aplastic anemia / Agranulocytosis / Ataxia
- **D** - Diplopia / Dizziness
- **S** - Stevens-Johnson syndrome (SJS)

---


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
