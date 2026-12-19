---
status: pending
tags: []
subject: Pharmacology
topic: Alcohols
up: 559
---

# Psychostimulants - Amphetamines

Amphetamines are a class of psychomotor stimulants and sympathomimetics that exert profound excitatory effects on the [[central nervous system]] (CNS) and peripheral autonomic nervous system. They are widely known both for their clinical utility in specific psychiatric and neurological conditions and for their high potential as [[drugs of abuse]].

#### Mechanism of Action
Amphetamines act indirectly to increase the presence of biogenic amines—specifically [[Dopamine Precursor - Levodopa|dopamine]] (DA), [[norepinephrine]] (NE), and [[serotonin]] (5-HT)—in the synaptic cleft. 

1. **Reuptake Inhibition:** They serve as competitive substrates for the plasma membrane transporters DAT (Dopamine Transporter) and NET (Norepinephrine Transporter), blocking the physiological reuptake of these neurotransmitters.
2. **Vesicular Depletion:** They enter the presynaptic terminal and interact with the vesicular monoamine transporter 2 (VMAT2), displacing stored endogenous monoamines from the synaptic vesicles into the cytoplasm.
3. **Reverse Transport:** The accumulation of cytoplasmic monoamines causes the membrane transporters (DAT and NET) to work in reverse, expelling neurotransmitters into the synapse independent of an action potential.
4. **Enzyme Inhibition:** At higher concentrations, amphetamines inhibit the degradation enzyme [[Monoamine Oxidase Inhibitors|monoamine oxidase]] (MAO), further increasing cytoplasmic neurotransmitter levels.

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of amphetamines on the presynaptic neuron, detailing VMAT2 inhibition, displacement of monoamines, MAO inhibition, and reverse transport via DAT and NET

#### Pharmacological Effects
* **Central Nervous System (CNS):** Stimulation of the [[reticular activating system]] leads to wakefulness, alertness, and a decreased sense of fatigue. They stimulate the medullary respiratory center and suppress the [[hypothalamic feeding center]], leading to anorexia.
* **Cardiovascular System (CVS):** Increased sympathetic outflow leads to sustained elevations in systolic and diastolic [[blood pressure]] and cardiac output. Heart rate may be increased or reflexively slowed.
* **Psychological:** Elevation of mood, euphoria, increased initiative, and increased motor and speech activities. Prolonged use eventually causes severe depression and fatigue.

#### Therapeutic Uses
Despite their profound effects, clinical indications for amphetamines are strictly limited due to their status as Schedule II controlled substances (high abuse potential).

| Indication | Rationale & Clinical Notes |
| :--- | :--- |
| **[[Attention deficit hyperactivity disorder]] ([[Attention Deficit Hyperactivity Disorder\|ADHD]])** | Drugs like Dextroamphetamine, Methylphenidate, and Lisdexamfetamine improve attention span, concentration, and performance in school or work. |
| **[[Narcolepsy]]** | Used to combat uncontrollable bouts of daytime sleepiness, though Modafinil is generally preferred as a first-line agent. |
| **[[Obesity]]** | Used historically for appetite suppression; however, rapid tolerance to the anorexigenic effect and high abuse potential make this practice highly questionable today. |

#### Adverse Effects and Toxicity
Toxicity typically results from an extension of the therapeutic sympathomimetic and CNS-stimulating actions. 

* **CNS Toxicity:** Restlessness, dizziness, tremor, hyperactive reflexes, talkativeness, irritability, and insomnia. 
* **Psychiatric Effects:** High doses or chronic use can induce Amphetamine psychosis, a condition featuring delirium, paranoid hallucinations, panic states, and suicidal or homicidal tendencies that closely mimics [[schizophrenia]].
* **Cardiovascular Toxicity:** Headache, palpitations, lethal [[cardiac arrhythmias]], anginal pain, and circulatory collapse.
* **Gastrointestinal Toxicity:** Dry mouth, metallic taste, nausea, vomiting, and abdominal cramps.

> **Mnemonic for Amphetamine Toxicity: SPEED**
> **S**weating, Seizures, and Serotonin syndrome
> **P**sychosis, Paranoia, and Palpitations
> **E**uphoria and Energy (extreme)
> **E**levated blood pressure and heart rate
> **D**ecreased appetite and Dilated pupils (Mydriasis)

#### Overdose Management and Withdrawal
* **Sedation & Control:** Acute severe agitation and hyperthermia are managed primarily with [[benzodiazepines]] (e.g., Lorazepam or [[Anticonvulsants|Diazepam]]) to calm the patient and raise the seizure threshold. 
* **Enhancing Excretion:** Since amphetamines are weak bases, administering Ammonium chloride (NH4Cl) acidifies the urine. This promotes [[Influence of pH on Drugs#Ion Trapping|ion trapping]] of the drug in the renal tubules, significantly increasing its renal excretion.
* **Withdrawal Syndrome:** Abrupt cessation after chronic use leads to profound physical and psychological fatigue, severe depression, hypersomnolence, dysphoria, and bradycardia.

#### Important Illicit Derivatives
Several amphetamines are primarily encountered as illicit "designer drugs" or drugs of abuse.

1. **Methamphetamine ("Crystal meth", "Ice"):** Chemically related to amphetamine and ephedrine, it produces powerful central stimulant effects and euphoria with extreme abuse potential. 
2. **Methylenedioxymethamphetamine (MDMA, "Ecstasy", "Molly"):** An empathogen and hallucinogenic amphetamine that causes profound serotonin release. 
   * *Specific Adverse Effects:* Bruxism (teeth grinding) and trismus (jaw clenching). 
   * *Life-Threatening Complications:* Severe [[hyperthermia]], altered mental status, and serotonin syndrome. 
   * *Management:* Cooling, benzodiazepines, and in cases of severe serotonin syndrome, the serotonin antagonist Cyproheptadine (available only orally). Neuromuscular blockers and endotracheal intubation may be required to control life-threatening heat generation from muscle movement.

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
