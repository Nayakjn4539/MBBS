---
status: pending
tags: []
subject: Pharmacology
topic: Skeletal Muscle Relaxants
up: 357
---

# Centrally Acting Muscle Relaxants

### Centrally Acting Skeletal Muscle Relaxants

Centrally acting muscle relaxants are pharmacological agents that reduce [[muscle tone]] and spasticity by acting primarily on the cerebrospinal axis and higher centers without causing a loss of consciousness. While they do not completely block neuromuscular transmission to cause flaccid paralysis, all drugs in this category possess varying degrees of sedative properties.

> [!warning] Diagram Alert
> Flowchart classifying centrally acting skeletal muscle relaxants based on their primary mechanism of action and structural derivatives

#### Classification of Centrally Acting Muscle Relaxants
These agents are classified based on their primary receptor targets and chemical origins:
*   **GABA-A agonists**: [[Anticonvulsants|Diazepam]] and other [[benzodiazepines]].
*   **GABA-B agonists**: Baclofen.
*   **Central alpha-2 adrenergic agonists**: Tizanidine.
*   **[[Centrally Acting Muscle Relaxants - Mephenesin Congeners#Mephenesin|Mephenesin]] and congeners**: Carisoprodol, chlorzoxazone, chlormezanone, and methocarbamol.
*   **Other agents**: Thiocolchicoside, riluzole, [[gabapentin]], and progabide.

---

#### Major Pharmacological Agents

**1. Baclofen**
*   **Mechanism of Action**: It is an orally effective GABA-B receptor agonist that acts at both presynaptic and postsynaptic sites. It induces membrane hyperpolarization and prevents the influx of calcium ions, subsequently reducing the release of excitatory neurotransmitters (like glutamate) in the spinal cord.
*   **Therapeutic Uses**: Effectively relieves spasticity associated with [[multiple sclerosis]], spinal cord injury, and [[cerebral palsy]]. It is also used in severe low back pain and to reduce craving in patients with chronic alcoholism.
*   **Adverse Effects**: Common side effects include drowsiness, weakness, and ataxia.
*   **Clinical Pearl**: Abrupt withdrawal must be avoided as it can trigger anxiety, palpitations, and hallucinations. To minimize systemic adverse effects in severe cases, it can be administered via intrathecal injection.

**2. Diazepam and Benzodiazepines**
*   **Mechanism of Action**: Bind to GABA-A receptors to facilitate [[gamma-aminobutyric acid]] (GABA)-mediated neuronal inhibition by increasing the frequency of chloride channel openings. They reduce skeletal muscle tone by inhibiting polysynaptic reflexes within the spinal cord.
*   **Therapeutic Uses**: Useful for [[Excitation-Contraction Coupling#Muscle Relaxation|muscle relaxation]] in spinal injuries, [[tetanus]], cerebral palsy, and local muscle spasms.
*   **Limitations**: Their utility is often limited by a high abuse potential and significant central nervous system depression. Overdose or severe toxicity can be reversed using the specific antagonist flumazenil.

> **Mnemonic for the clinical uses of Diazepam:** **AC DIA(Z E)PAM**
> *   **A** - Anxiolytic
> *   **C** - Conscious sedation
> *   **D** - Diagnostic procedures
> *   **I** - Insomnia
> *   **A** - Alcohol withdrawal symptoms
> *   **Z** - Seizures (Anticonvulsant)
> *   **P** - Preanaesthetic medication
> *   **A** & **M** - Muscle relaxant

**3. Tizanidine**
*   **Mechanism of Action**: A central alpha-2 adrenergic receptor agonist and congener of clonidine. It inhibits the release of excitatory neurotransmitters in the spinal cord.
*   **Therapeutic Uses**: Provides effective relief from spasticity due to multiple sclerosis and spinal cord injury. It is advantageous over clonidine as it causes comparatively less [[blood pressure]] lowering at muscle-relaxing doses.
*   **Adverse Effects**: Dizziness, [[sedation]], and dry mouth.
*   **Interactions & Precautions**: Extensive metabolism via CYP1A2 means its levels dangerously elevate when co-administered with inhibitors like [[fluvoxamine]] or [[ciprofloxacin]]. The drug must be tapered down slowly to prevent rebound spasms, [[tachycardia]], and [[Systemic hypertension|hypertension]].

**4. Mephenesin and Congeners**
*   **Drugs**: Includes carisoprodol, methocarbamol, chlormezanone, and chlorzoxazone.
*   **Mechanism of Action**: They primarily block spinal internuncial neurons to modulate the reflexes responsible for maintaining muscle tone.
*   **Therapeutic Uses**: Extensively prescribed for acute muscle spasms caused by local trauma, sprains, or overstretching. 
*   **Clinical Pearl**: All drugs in this category induce sedation. Carisoprodol also displays weak analgesic properties, antipyretic properties, and anticholinergic properties. Mephenesin itself is largely obsolete clinically due to severe gastric irritation and risks of [[thrombophlebitis]] and hemolysis on intravenous administration.

**5. Other Agents**
*   **Gabapentin and Pregabalin**: Originally developed as anticonvulsants, they bind to the alpha2-delta subunit of voltage-gated [[Methods of Transport Across cell Membrane|calcium channels]] and are beneficial for persistent muscle spasms and neuropathic pain.
*   **Riluzole**: Specifically approved for [[amyotrophic lateral sclerosis]] (ALS). It acts by blocking [[Ion channels and pores|sodium channels]] and inhibiting glutamate release, helping to delay disease progression and the need for ventilator support.

---

#### Clinical Indications of Centrally Acting Muscle Relaxants

| Indication | Description & Preferred Drugs |
| :--- | :--- |
| **Acute Muscle Spasms** | Occur due to muscle trauma, sprains, tearing of ligaments, [[fibrositis]], [[bursitis]], or rheumatic disorders. Treated primarily with mephenesin-like agents and benzodiazepines, often paired with NSAIDs. |
| **Spastic Neurological Diseases** | Chronic excessive muscle tone due to withdrawal of descending inhibitory influences on the stretch reflex. Seen in [[hemiplegia]], paraplegia, spinal injuries, multiple sclerosis, and cerebral palsy. Managed with baclofen, tizanidine, or diazepam. |
| **Painful Spasmodic Syndromes** | Used symptomatically in conditions like [[torticollis]], lumbago, and specific neuralgias. |
| **Anxiety and Tension** | Increased muscle tone often attends severe anxiety states. Diazepam and related drugs provide dual benefit via antianxiety properties and muscle relaxant actions. |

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
