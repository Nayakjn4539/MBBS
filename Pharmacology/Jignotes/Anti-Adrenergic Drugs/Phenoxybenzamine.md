---
status: pending
tags: []
subject: Pharmacology
topic: Anti-Adrenergic Drugs
up: 101
---

# Phenoxybenzamine

Phenoxybenzamine is a potent, synthetic, **nonselective, irreversible alpha-adrenergic receptor antagonist** (a haloalkylamine derivative). It acts by blocking both $\alpha_1$ and $\alpha_2$ receptors and is primarily utilized in the management of catecholamine-secreting tumors.

#### Mechanism of Action
*   **Irreversible Covalent Binding**: Phenoxybenzamine binds covalently to alpha-adrenergic receptors, causing an irreversible (non-equilibrium) blockade. 
*   **Duration**: Due to its irreversible nature, the restoration of normal vascular tone requires the synthesis of new alpha-adrenergic receptors, giving the drug a remarkably long duration of action (lasting **3 to 4 days**).
*   **Additional Receptor Blockade**: At higher doses, it can also block [[Histamine#Histamine Receptors|histamine receptors]], [[Serotonin#Serotonin Receptors|serotonin receptors]] (5-HT), and muscarinic cholinergic receptors.
*   **Reuptake Inhibition**: It inhibits the neuronal reuptake of [[norepinephrine]] into adrenergic nerve terminals, which contributes to an increased concentration of [[catecholamines]] in the synaptic cleft.

#### Hemodynamic and Physiological Effects
*   **Cardiovascular System**: Produces a progressive decrease in peripheral vascular resistance and [[blood pressure]]. The fall in blood pressure is primarily postural because the drug causes more prominent venodilatation than arteriolar dilatation. 
*   **Cardiac Output**: Leads to an increase in [[cardiac output]] and heart rate (reflex tachycardia) mediated by the [[baroreceptor reflex]] and the enhanced release of norepinephrine due to the blockade of presynaptic $\alpha_2$ receptors.
*   **Fluid Shifts**: Tends to shift blood from the [[pulmonary circulation]] to the systemic circulation and moves fluid from the extravascular compartment to the vascular compartment.

> [!warning] Diagram Alert
> Flowchart illustrating the irreversible binding of phenoxybenzamine to alpha-receptors, leading to venodilatation, decreased peripheral resistance, and subsequent reflex tachycardia

#### Pharmacokinetics
*   **Absorption**: Oral absorption is erratic and incomplete. 
*   **Distribution**: Highly lipid-soluble; it readily crosses the Blood-Brain Barrier. Chronic administration leads to its accumulation in adipose tissue.
*   **Routes of Administration**: 
    *   **Oral**: Standard route for chronic therapy.
    *   **Intravenous (IV)**: Administered via slow IV infusion. 
    *   *Contraindicated Routes*: Intramuscular (IM) and Subcutaneous (SC) injections are strictly avoided as they are highly irritating and can cause severe pain, ischemic necrosis, and sloughing.
*   **Metabolism & Excretion**: Most of the IV dose is excreted in the urine within 24 hours, but covalently bound traces remain in tissues for prolonged periods.

#### Clinical Uses
*   **[[General Medicine/Jignotes/Endocrine/Pheochromocytoma]] (Primary Indication)**: 
    *   *Preoperative Management*: Used for 1 to 3 weeks prior to surgical excision of the tumor to control episodes of severe [[Systemic hypertension|hypertension]], restore plasma volume, and prevent intraoperative hypertensive crises.
    *   *Inoperable/Malignant Cases*: Used for long-term medical management of the disease.
    *   *Important Clinical Rule*: A beta-adrenergic receptor antagonist (like propranolol) may be added to control [[tachycardia]] or [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]], but it **must** only be given *after* $\alpha$-blockade is established with phenoxybenzamine. Giving a $\beta$-blocker alone would leave $\alpha_1$-mediated vasoconstriction unopposed, precipitating a potentially fatal hypertensive crisis.
*   **Peripheral Vascular Disease**: Occasionally utilized to treat vasospastic conditions like Raynaud disease and frostbite.
*   **Autonomic Hyperreflexia**: Used off-label to control manifestations in patients with spinal cord transection.

#### Dosage
*   **Oral**: 20–60 mg/day (usually given in two or three divided doses).
*   **Intravenous**: 1 mg/kg given via slow IV infusion over 1 hour.

#### Adverse Effects
The side effects of phenoxybenzamine are predominantly related to its widespread sympathetic blockade:
*   **Cardiovascular**: Severe [[postural hypotension]] (orthostatic hypotension), palpitations, reflex tachycardia, and potential precipitation of [[cardiac arrhythmias]] or [[Myocardial Infarction)|myocardial infarction]] in predisposed individuals.
*   **Sexual Dysfunction**: Reversible inhibition of ejaculation (due to impaired smooth muscle contraction in the vas deferens and ejaculatory ducts).
*   **Respiratory**: Nasal stuffiness (due to unopposed vasodilation in the nasal mucosa).
*   **Ocular**: Miosis (pupillary constriction).
*   **Central Nervous System**: Oral doses can cause lethargy, tiredness, and depression. Rapid IV injection may cause CNS stimulation, nausea, and vomiting.
*   **Toxicity/Carcinogenicity**: Proven to be mutagenic in the Ames test. Repeated administration in experimental animals has been linked to peritoneal sarcomas and lung tumors. 

#### Mnemonic
To easily remember the key features of Phenoxybenzamine, use the mnemonic **PHENOMENAL**:
*   **P** - Pheochromocytoma (Main indication)
*   **H** - Hypotension (Postural/Orthostatic)
*   **E** - Ejaculation inhibition
*   **N** - Nasal stuffiness
*   **O** - Oral and slow IV routes only (No IM/SC)
*   **M** - Miosis / Mutagenic in animals
*   **E** - Extended duration (Irreversible binding)
*   **N** - Non-selective ($\alpha_1$ and $\alpha_2$ blockade)
*   **A** - Adipose tissue accumulation
*   **L** - Long-lasting (3 to 4 days)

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
