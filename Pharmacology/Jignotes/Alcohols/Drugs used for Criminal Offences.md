---
status: pending
tags: []
subject: Pharmacology
topic: Alcohols
up: 564
---

### Drugs Used for Criminal Offences

*Clinical Note: While the specific forensic application of these drugs in criminal offences (e.g., drug-facilitated sexual assault or "date rape") is derived from external clinical and forensic knowledge, the pharmacological properties, effects, and antidotes of the mentioned drugs are directly supported by the provided sources.*

These drugs are utilized to incapacitate a victim, rendering them vulnerable to criminal acts. The substances predominantly act as potent Central Nervous System (CNS) depressants and profoundly alter mood, memory, and motor coordination.

#### 1. [[Effects of Alcohol|Ethanol]] (Alcohol)
*   **Role in Criminal Offences**: Ethanol is the most widely abused drug and the most common substance implicated in drug-facilitated crimes, often used to impair or incapacitate victims. 
*   **Mechanism of Action**: It acts as a CNS depressant that enhances GABAergic inhibition and inhibits excitatory NMDA receptors.
*   **Effects**: Decreases inhibitions, impairs judgment, causes sedation, and in higher doses, leads to [[anterograde amnesia]] (blackouts) and loss of consciousness.
*   **Synergism**: Co-ingestion with other depressants (like [[benzodiazepines]] or [[barbiturates]]) synergistically enhances CNS depression, which can easily become fatal.

#### 2. Gamma-hydroxybutyrate (GHB)
*   **Overview**: A naturally occurring analogue of [[Gamma-Aminobutyric Acid|GABA]], often referred to colloquially as "liquid ecstasy."
*   **Mechanism of Action**: Acts as an agonist at GABA-B receptors and specific extrasynaptic GABA-A receptors.
*   **Effects**: Produces rapid sedation, euphoria, loss of inhibitions, and severe anterograde amnesia. Higher doses can cause deep coma, respiratory depression, and seizures.
*   **Clinical use**: Medically formulated as sodium oxybate, it is used for the treatment of cataplexy and [[narcolepsy]].

#### 3. Benzodiazepines (e.g., Flunitrazepam)
*   **Overview**: Potent, fast-acting benzodiazepines (like flunitrazepam, colloquially known as "roofies") are widely recognized in criminal contexts to cause rapid incapacitation.
*   **Mechanism of Action**: Binds to the benzodiazepine binding site on the GABA-A receptor, potentiating the inhibitory effects of GABA by increasing the frequency of chloride channel opening.
*   **Effects**: Causes profound sedation, muscle relaxation, anterograde amnesia, and loss of motor coordination.
*   **Toxicity/Overdose**: Overdose can be fatal due to respiratory depression and cerebral hypoxia, especially when combined with ethanol. The specific antidote is Flumazenil.

#### 4. Ketamine
*   **Overview**: A derivative of phencyclidine (PCP) used medically as a dissociative anaesthetic.
*   **Mechanism of Action**: Acts as a non-competitive antagonist at the NMDA receptor (glutamate receptor).
*   **Effects**: Induces a state of dissociative anaesthesia characterized by profound [[analgesia]], amnesia, catalepsy, and unresponsiveness to the environment without a true loss of consciousness. It frequently causes hallucinations and delirium.

#### 5. [[Scopolamine]] (Hyoscine)
*   **Overview**: A potent muscarinic antagonist (anticholinergic).
*   **Mechanism of Action**: Competitively blocks [[muscarinic receptors]] in the CNS and periphery.
*   **Use in Crime**: Historically used in narcoanalysis (truth serum). In criminal contexts, it can induce a highly suggestible state.
*   **Effects**: Produces amnesia, sedation, confusion, and disorientation. It is associated with classic anticholinergic side effects like dry mouth, blurred vision, and tachycardia.

#### 6. Chloral Hydrate
*   **Overview**: An older sedative-hypnotic drug.
*   **Use in Crime**: Known colloquially as "knockout drops" when mixed surreptitiously with alcohol.
*   **Mechanism of Action**: It is rapidly hydrolysed to trichloroethanol, which acts similarly to barbiturates on GABA-A receptors.
*   **Effects**: Rapid onset of deep sleep, rendering the victim unconscious and highly vulnerable.

### Management of Drug-Facilitated Toxicity
*   **Resuscitation**: The first priority is to maintain a patent airway and prevent aspiration of vomitus (Airway, Breathing, Circulation).
*   **Gastric Lavage**: Helpful only if the patient is brought in very shortly after ingestion, which is exceedingly rare in criminal cases.
*   **Toxicological Screening**: Obtain urine and blood samples early. Urine toxicology screens utilize immunoassays to rapidly detect common drugs of abuse like benzodiazepines and opiates.
*   **Specific Antidotes**:
    *   **Benzodiazepines**: Flumazenil (0.2 mg/min IV) acts as a specific benzodiazepine receptor antagonist.
    *   **Scopolamine/Anticholinergics**: Physostigmine.
    *   **Alcohol/CNS Depressants**: Supportive treatment, maintenance of fluid and electrolyte balance, and correction of hypoglycaemia with glucose infusion.

> [!warning] Diagram Alert
> Flowchart detailing the emergency management and toxicological screening steps for a patient presenting with suspected drug-facilitated assault

### Mnemonic for Common Drugs of Abuse/Criminal Offences
**"B-C-A-S-H"** for CNS Depressants & Sedatives used to incapacitate:
*   **B**enzodiazepines (e.g., Flunitrazepam)
*   **C**hloral Hydrate
*   **A**lcohol (Ethanol)
*   **S**copolamine
*   **H**ydroxybutyrate (GHB)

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
