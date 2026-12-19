---
status: pending
tags: []
subject: Pharmacology
topic: Antianxiety Drugs
up: 525
Date: 2026-12-01
Time: 23:18
video link:
---
# Benzodiazepines as Antianxiety Drugs
### Overview of [[Benzodiazepines]] as Antianxiety Drugs
Benzodiazepines (BZDs) are a class of widely prescribed [[central nervous system]] (CNS) ==depressants== used primarily to relieve anxiety (anxiolytic), produce [[sedation]], induce sleep (hypnotic), prevent [[seizures]] (anticonvulsant), and relax skeletal muscles. They have largely replaced older agents like [[barbiturates]] due to a higher therapeutic index, a lower ceiling of CNS depression, and the availability of a specific competitive antagonist (Flumazenil).
### Mechanism of Action
*   **Target Receptor**: Benzodiazepines bind to a specific, high-affinity allosteric site on the **GABAA receptor-chloride ion channel complex**, which is distinct from the [[Gamma-Aminobutyric Acid|GABA]] binding site.
*   **Location**: The binding site is located at the interface of the **$\alpha$ subunit** and **$\gamma$ subunit** of the GABAA receptor pentamer.
*   **Action**: They act as **positive allosteric modulators (PAMs)**. They enhance the inhibitory effect of GABA (the major inhibitory [[Neurotransmitter Exocytosis|neurotransmitter]] in the brain) by increasing the **frequency** of chloride channel openings (unlike barbiturates, which increase the *duration* of opening).
*   **Result**: Increased influx of chloride ions (Cl-) causes hyperpolarization of the [[neuron]], decreasing neurotransmission and leading to overall CNS depression.
*   **Subunit Specificity**:
    *   **$\alpha$ subunit**: Mediates sedation, hypnosis, [[anterograde amnesia]], and anticonvulsant effects.
    *   **$\alpha_2$ and $\alpha_3$ subunits**: Mediate anxiolytic and muscle relaxant effects.

> [!warning] Diagram Alert
> Flowchart showing GABA binding to GABAA receptor, Benzodiazepine binding to its allosteric site, increased frequency of chloride channel opening, influx of chloride ions, neuronal hyperpolarization, and resulting anxiolytic effect
```mermaid
graph TD
    %% Styling Classes
    classDef default fill:#fdfefe,stroke:#34495e,stroke-width:1.5px,color:#2c3e50;
    classDef ligand fill:#ebf5fb,stroke:#2980b9,stroke-width:2px,color:#1a5276;
    classDef receptor fill:#fef9e7,stroke:#f39c12,stroke-width:2px,color:#7d6608;
    classDef cellular fill:#eafaf1,stroke:#27ae60,stroke-width:2px,color:#196f3d;
    classDef subunit fill:#f4ecf7,stroke:#8e44ad,stroke-width:2px,color:#512e5f;
    classDef clinical fill:#fdedec,stroke:#c0392b,stroke-width:2px,color:#78281f;

    %% Molecular & Ligand Level
    GABA["Endogenous GABA<br/>(Primary Inhibitory Neurotransmitter)"]:::ligand
    BZD["Benzodiazepine (BZD)<br/>(Positive Allosteric Modulator)"]:::ligand
    GABAA["GABA-A Receptor Complex<br/>(Pentameric Ligand-Gated Cl⁻ Ion Channel)"]:::receptor

    GABA -->|"Binds to orthosteric site (α/β subunit interface)"| GABAA
    BZD -->|"Binds to allosteric site (α/γ2 subunit interface)"| GABAA

    %% Biophysical Mechanism
    PAM["Positive Allosteric Modulation (PAM)<br/>(Conformational shift → ↑ Receptor affinity for GABA)"]:::receptor
    GABAA --> PAM

    GATING["↑ Frequency of Cl⁻ Channel Openings<br/>(Gating efficiency enhanced; channel duration unchanged)"]:::cellular
    PAM --> GATING

    INFLUX["Increased Influx of Chloride Ions (Cl⁻)<br/>(Extracellular space → Intracellular neuronal soma)"]:::cellular
    GATING --> INFLUX

    HYPERPOL["Neuronal Membrane Hyperpolarization<br/>(Resting membrane potential shifts more negative)"]:::cellular
    INFLUX --> HYPERPOL

    IPSP["↑ Inhibitory Post-Synaptic Potentials (IPSPs)<br/>(Significantly elevates threshold for action potential generation)"]:::cellular
    HYPERPOL --> IPSP

    DEPRESSION["Widespread Neuronal Inhibition / CNS Depression<br/>(Dampening of excitatory polysynaptic circuits)"]:::cellular
    IPSP --> DEPRESSION

    %% Functional Subunit Cascade (Vertical Subgraph Architecture to prevent wide horizontal expansion)
    subgraph Path_Anxiolysis ["Pathway 1: Limbic Circuit Regulation"]
        ALPHA_ANX["α2 and α3 Subunit Mediation<br/>(Concentrated in amygdala, hippocampus & striatum)"]:::subunit
        ANX["Suppression of Anxiety (Anxiolysis)<br/>• Blunted amygdalar hyperactivation<br/>• ↓ Autonomic fear response and panic manifestations<br/>• ↓ Somatic and visceral motor agitation"]:::clinical
        ALPHA_ANX --> ANX
    end

    subgraph Path_Sleep_Seizure ["Pathway 2: Thalamocortical & Brainstem Regulation"]
        ALPHA_SED["α1 Subunit Mediation<br/>(Widespread in cerebral cortex, thalamus & cerebellar Purkinje cells)"]:::subunit
        SLEEP["Sleep Induction & Sedation (Hypnosis)<br/>• ↓ Sleep onset latency<br/>• ↑ Total sleep duration (Stage 2 NREM ↑)<br/>• Suppression of nocturnal awakenings & REM sleep"]:::clinical
        SEIZURE["Suppression of Seizures (Anticonvulsant)<br/>• Elevated cortical seizure threshold<br/>• Arrest of paroxysmal epileptic firing spread<br/>• Rapid termination of status epilepticus"]:::clinical
        ALPHA_SED --> SLEEP
        ALPHA_SED --> SEIZURE
    end

    subgraph Path_Amnesia ["Pathway 3: Hippocampal Memory Encoding Regulation"]
        ALPHA_AMN["α1 and α5 Subunit Mediation<br/>(Predominant in hippocampal pyramidal neurons)"]:::subunit
        AMN["Induction of Anterograde Amnesia<br/>• Blockade of long-term potentiation (LTP) in hippocampus<br/>• Inability to consolidate new episodic memory traces<br/>• Retrograde & procedural memory remain fully intact"]:::clinical
        ALPHA_AMN --> AMN
    end

    %% Routing to Vertical Subgroups
    DEPRESSION --> ALPHA_ANX
    DEPRESSION --> ALPHA_SED
    DEPRESSION --> ALPHA_AMN

    %% Retrograde / Inhibitory Feedback Loop
    DEPRESSION -.->|"Retrograde dampening of ascending monoaminergic arousal"| GABAA

    %% Link Styling: Green for anterograde/forward flow, Orange for retrograde/feedback loop
    linkStyle default stroke:#27ae60,stroke-width:2px;
    linkStyle 15 stroke:#e67e22,stroke-width:2px,stroke-dasharray:5 5;
```
### Pharmacological Actions
1.  **Reduction of Anxiety and Aggression**: At low doses, BZDs selectively inhibit neuronal circuits in the [[limbic system]] of the brain (mediated primarily by $\alpha_2$GABAA receptors), producing a calming effect.
2.  **Sedation and Hypnosis**: At higher doses, they induce sleep and decrease alertness.
3.  **[[Excitation-Contraction Coupling#Muscle Relaxation|Muscle Relaxation]]**: Reduce skeletal muscle tone via a central action on polysynaptic reflexes in the spinal cord.
4.  **Anticonvulsant Effect**: Elevate the seizure threshold and prevent the spread of abnormal electrical activity in the brain.
5.  **Anterograde Amnesia**: Impair the ability to form new memories after the drug is administered, which is highly beneficial during unpleasant medical procedures.
### Pharmacokinetics
*   **Absorption**: Generally well absorbed after oral administration. Lipid solubility varies among agents, which dictates the onset of action and passage into the brain.
*   **Distribution**: Highly lipid-soluble; widely distributed throughout the body. They easily cross the Blood-Brain Barrier (Blood-Brain Barrier) and the placental barrier. They are highly bound to [[plasma proteins]].
*   **Metabolism**: Most are extensively metabolized in the liver by the cytochrome P450 system (especially CYP3A4 and CYP2C19). Many produce **active metabolites** (e.g., desmethyldiazepam) with long half-lives, leading to cumulative effects and prolonged action with chronic use.
    *   *Exceptions*: Lorazepam, Oxazepam, and Temazepam bypass Phase I oxidation and undergo only direct glucuronide conjugation. They do not form active metabolites and are safer in elderly patients and those with hepatic impairment.
*   **Excretion**: Metabolites are excreted primarily in the urine.
```mermaid
graph TD

    %% Root and Mechanism of Action
    Root["Classification of Benzodiazepines (BZDs)"]:::titleNode
    MOA["Primary Mechanism of Action:<br/>Positive Allosteric Modulator (PAM) at GABA_A Receptor<br/>(&quot;Binds α-γ subunit interface → ↑ Frequency of Cl− channel opening → Hyperpolarization → CNS depression&quot;)"]:::moaNode

    Root --> MOA

    %% Core Classification Branches
    MOA --> PK_Head["Pharmacokinetic Classification<br/>(Categorized by Elimination Half-Life & Duration of Action)"]:::sectionNode
    MOA --> Dec_Head["Clinical Decision & Safety Pathways<br/>(Metabolic Clearance & Antagonist Reversal)"]:::sectionNode

    %% Layout hierarchy between sections
    PK_Head ~~~ Dec_Head

    %% ------------------------------------------------------------------------
    %% SUBGRAPH 1: PHARMACOKINETIC DURATION OF ACTION CLASSIFICATION
    %% ------------------------------------------------------------------------
    subgraph PK_Section ["Pharmacokinetic Classification (Duration of Action)"]
        direction TB

        %% Sub-categories
        US_Cat["1. Ultra-Short Acting<br/>(&quot;t½ < 6 Hours&quot;)"]:::classNode
        SI_Cat["2. Short-to-Intermediate Acting<br/>(&quot;t½: 6–24 Hours&quot;)"]:::classNode
        LA_Cat["3. Long Acting<br/>(&quot;t½ > 24 Hours • Active Metabolites&quot;)"]:::classNode

        PK_Head --> US_Cat
        PK_Head --> SI_Cat
        PK_Head --> LA_Cat

        %% Ultra-Short Child Nodes (Independent)
        US_D1["Midazolam<br/>(&quot;t½ ~ 1.5–3 h • High lipophilicity, rapid onset → Preanesthetic & IV conscious sedation&quot;)"]:::drugNode
        US_D2["Triazolam<br/>(&quot;t½ ~ 2–3 h • Rapid onset → Severe sleep-onset insomnia; risk of daytime anxiety&quot;)"]:::drugNode
        US_D3["Remimazolam<br/>(&quot;t½ < 1 h • Ultra-rapid ester hydrolysis by plasma esterases → Procedural sedation&quot;)"]:::drugNode

        US_Cat --> US_D1
        US_Cat --> US_D2
        US_Cat --> US_D3

        %% Vertical Stacking for Ultra-Short
        US_D1 ~~~ US_D2
        US_D2 ~~~ US_D3

        %% Short-to-Intermediate Child Nodes (Independent)
        SI_D1["Alprazolam<br/>(&quot;t½ ~ 12 h • High potency, mild antidepressant action → Panic disorder & GAD&quot;)"]:::drugNode
        SI_D2["Lorazepam<br/>(&quot;t½ ~ 10–20 h • Direct glucuronidation, no active metabolite → 1st-line DOC in Status Epilepticus&quot;)"]:::drugNode
        SI_D3["Oxazepam<br/>(&quot;t½ ~ 8–12 h • Direct glucuronidation, polar slow entry → Safe in elderly & hepatic disease&quot;)"]:::drugNode
        SI_D4["Temazepam<br/>(&quot;t½ ~ 10–20 h • Direct glucuronidation, slow oral absorption → Sleep-maintenance insomnia&quot;)"]:::drugNode
        SI_D5["Estazolam<br/>(&quot;t½ ~ 10–24 h • Hydroxylated & glucuronidated → Hypnotic for insomnia maintenance&quot;)"]:::drugNode

        SI_Cat --> SI_D1
        SI_Cat --> SI_D2
        SI_Cat --> SI_D3
        SI_Cat --> SI_D4
        SI_Cat --> SI_D5

        %% Vertical Stacking for Short-to-Intermediate
        SI_D1 ~~~ SI_D2
        SI_D2 ~~~ SI_D3
        SI_D3 ~~~ SI_D4
        SI_D4 ~~~ SI_D5

        %% Long-Acting Child Nodes (Independent)
        LA_D1["Diazepam<br/>(&quot;t½ ~ 30–60 h • Active nordazepam t½ up to 100 h → Status epilepticus, muscle spasms, anxiety&quot;)"]:::drugNode
        LA_D2["Chlordiazepoxide<br/>(&quot;t½ ~ 15–40 h • Smooth prolonged action → Preferred in Alcohol Withdrawal Syndrome&quot;)"]:::drugNode
        LA_D3["Flurazepam<br/>(&quot;Active metabolite desalkylflurazepam t½ 40–100 h → Insomnia; high risk of hangover sedation&quot;)"]:::drugNode
        LA_D4["Clonazepam<br/>(&quot;t½ ~ 20–50 h • High potency → Absence & myoclonic seizures, panic disorder, mania adjunct&quot;)"]:::drugNode
        LA_D5["Clobazam<br/>(&quot;1,5-Benzodiazepine • t½ ~ 18–42 h • Lower sedation → Lennox-Gastaut syndrome & refractory epilepsy&quot;)"]:::drugNode
        LA_D6["Clorazepate<br/>(&quot;Prodrug • Rapid gastric acid decarboxylation → Active nordazepam → GAD & seizure adjunct&quot;)"]:::drugNode

        LA_Cat --> LA_D1
        LA_Cat --> LA_D2
        LA_Cat --> LA_D3
        LA_Cat --> LA_D4
        LA_Cat --> LA_D5
        LA_Cat --> LA_D6

        %% Vertical Stacking for Long-Acting
        LA_D1 ~~~ LA_D2
        LA_D2 ~~~ LA_D3
        LA_D3 ~~~ LA_D4
        LA_D4 ~~~ LA_D5
        LA_D5 ~~~ LA_D6
    end

    %% ------------------------------------------------------------------------
    %% SUBGRAPH 2: CLINICAL DECISION, SAFETY & REVERSAL PATHWAYS
    %% ------------------------------------------------------------------------
    subgraph Dec_Section ["Clinical Decision & Management Pathways"]
        direction TB

        %% Decision 1: Hepatic Impairment / Elderly
        DecHep{"Is the patient elderly or diagnosed with hepatic impairment / liver failure?"}:::decisionNode
        Dec_Head --> DecHep

        DecHep -->|"Yes"| YesHep["Yes"]:::yesNode
        DecHep -->|"No"| NoHep["No"]:::noNode

        YesHep --> TreatHep["Prescribe directly glucuronidated BZDs without Phase I CYP450 active metabolites: Lorazepam, Oxazepam, or Temazepam (&quot;LOT&quot;)"]:::treatNode
        NoHep --> TreatNoHep["Standard oxidative BZDs with CYP3A4/2C19 Phase I active metabolites acceptable: Diazepam, Chlordiazepoxide, or Flurazepam"]:::treatNode

        %% Decision 2: Overdose & Antidote Reversal
        DecTox{"Does the patient present with acute BZD overdose, severe CNS depression, or respiratory compromise?"}:::decisionNode
        Dec_Head --> DecTox

        DecTox -->|"Yes"| YesTox["Yes"]:::yesNode
        DecTox -->|"No"| NoTox["No"]:::noNode

        YesTox --> TreatTox["Administer specific competitive BZD antagonist: IV Flumazenil (0.2 mg IV titrated up to 1–2 mg; short t½ ~1 h, monitor for resedation & seizures) + Airway Support"]:::antagNode
        NoTox --> TreatNoTox["Continue supportive care, close hemodynamic observation, and gradual dose tapering (&quot;Avoid abrupt cessation to prevent rebound insomnia & withdrawal seizures&quot;)"]:::treatNode

        %% Internal layout spacing
        TreatHep ~~~ DecTox
    end

    %% Retrograde Inhibitory Feedback Arrow (Orange)
    TreatTox -->|"Competitive Antagonist Reversal (&quot;Retrograde Blockade of BZD Receptor Site on GABA_A Receptor&quot;)"| MOA

    %% Link Styling (Green for flow-aligned arrows, Orange for retrograde feedback, None for invisible positioning links)
    linkStyle default stroke:#16a34a,stroke-width:2px,fill:none;
    linkStyle 3,10,11,17,18,19,20,27,28,29,30,31,42 stroke:none,fill:none;
    linkStyle 43 stroke:#ea580c,stroke-width:2.5px,stroke-dasharray:5 5,fill:none;
```

### Specific Benzodiazepines Used for Anxiety
| Drug                                                 | Onset / Duration                         | Clinical Features & Uses                                                                                                                                                                                            |
| :--------------------------------------------------- | :--------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| **[[Barbiturates and Benzodiazepines\|Alprazolam]]** | Fast onset / Intermediate-acting         | Highly effective for panic attacks, panic disorder, and anxiety associated with depression. Has a high risk of severe withdrawal symptoms.                                                                          |
| **[[Anticonvulsants\|Diazepam]]**                    | Fast onset / Long-acting                 | Broad-spectrum agent. Used for generalized anxiety disorder (GAD), muscle spasms, [[Treatment of Epilepsies#Status Epilepticus\|status epilepticus]], and alcohol withdrawal. Produces multiple active metabolites. |
| **Lorazepam**                                        | Intermediate onset / Intermediate-acting | Preferred in the elderly or those with [[Chronic Liver Disease\|liver disease]]. Used for acute anxiety states, status epilepticus, and as preanaesthetic medication.                                               |
| **Oxazepam**                                         | Slow onset / Short-acting                | Safe in hepatic impairment and the elderly. Used for short-lasting anxiety states.                                                                                                                                  |
| **Chlordiazepoxide**                                 | Slow onset / Long-acting                 | Slow oral absorption. Used for chronic anxiety and the management of [[Alcohol Toxicity#Alcohol Withdrawal Syndrome\|alcohol withdrawal syndrome]].                                                                 |
| **Clonazepam**                                       | Fast onset / Long-acting                 | Used for panic disorder and as an anticonvulsant for various types of [[epilepsy]].                                                                                                                                 |

> **Mnemonic for Benzodiazepines safe in Liver Failure or Elderly Patients:**
> **L O T**
> **L** - Lorazepam
> **O** - Oxazepam
> **T** - Temazepam (Note: Temazepam is primarily used for insomnia, but belongs to this safer pharmacokinetic group)
> *(These drugs go "Outside The Liver"'s complex Phase 1 oxidative metabolism)*

### Therapeutic Indications as Anxiolytics
*   **Acute Anxiety States**: Benzodiazepines are the drugs of choice for rapid, short-term relief of severe, debilitating anxiety.
*   **Panic Disorder and Panic Attacks**: Alprazolam and Clonazepam are highly effective for acute management.
*   **Generalized Anxiety Disorder (GAD)**: Used for short-term management or acute exacerbations, often while waiting for chronic medications like SSRIs or SNRIs to take full effect.
*   **Situational Anxiety / Phobias**: Extreme fear situations (e.g., fear of flying, claustrophobia, dental procedures).
*   **Preanaesthetic Medication**: To relieve pre-operative anxiety and induce conscious sedation and amnesia (e.g., [[Barbiturates and Benzodiazepines|Midazolam]], Diazepam).
*   **Alcohol Withdrawal Syndrome**: Long-acting agents like Chlordiazepoxide and Diazepam are used due to cross-tolerance to prevent withdrawal seizures and delirium tremens.

### Adverse Effects
*   **Central Nervous System Effects**: Drowsiness, sedation, confusion, ataxia (leading to an increased risk of falls and fractures in the elderly), cognitive impairment, and anterograde amnesia.
*   **Psychomotor Impairment**: Prolongation of reaction time. Patients must be warned against driving or operating heavy machinery.
*   **Paradoxical Effects**: Occasionally, they can cause excitement, irritability, aggression, and hallucinations (disinhibition reactions), especially with short-acting agents or in pediatric/elderly populations.
*   **Other Effects**: Increased appetite, weight gain, alterations in sexual function, blurred vision, and dry mouth.
*   **Respiratory and Cardiovascular Depression**: High doses or rapid intravenous administration can cause mild respiratory depression and [[Postural Hypotension|hypotension]]. This becomes severely life-threatening if combined with other CNS depressants like alcohol, opioids, or barbiturates.

### Tolerance, Dependence, and Withdrawal
*   **Tolerance**: Develops rapidly to the sedative and anticonvulsant effects with chronic use, but less so to the anxiolytic effects.
*   **Dependence**: Chronic use (> 1 to 2 weeks) carries a significant risk of psychological and physical dependence.
*   **Withdrawal Syndrome**: Abrupt discontinuation can precipitate rebound anxiety, insomnia, tremors, [[Sweating Mechanism|sweating]], [[tachycardia]], and in severe cases, life-threatening convulsions and delirium.
*   *Management*: The dosage must always be tapered gradually over weeks or months to prevent withdrawal manifestations.

### Antidote: Flumazenil
*   **Mechanism**: A competitive GABAA receptor antagonist that selectively blocks the binding site of benzodiazepines.
*   **Use**: Reverses the sedative and respiratory depressant effects of BZDs in cases of intentional drug overdose or to hasten recovery after general anesthesia.
*   **Administration**: Given by intravenous injection. It has a very short half-life (~1 hour), so repeated doses or continuous infusion may be required to prevent resedation as the antagonist wears off before the long-acting BZD does.
*   **Precaution**: Can precipitate acute withdrawal seizures in chronic BZD dependent patients or cause arrhythmias/seizures in patients with mixed overdoses involving Antidepressant Drugs (Antidepressant Drugs) or antipsychotics.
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
