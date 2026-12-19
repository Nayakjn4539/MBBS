---
status: pending
tags: []
subject: Pharmacology
topic: Skeletal Muscle Relaxants
up: 360
---

# Centrally Acting Muscle Relaxants - GABA mimetics

### Centrally Acting Muscle Relaxants

Centrally acting muscle relaxants are drugs that reduce [[muscle tone]] and spasticity by acting on higher centers in the [[central nervous system]] or the cerebrospinal axis, without causing loss of consciousness. They do not directly affect the neuromuscular junction (at therapeutic doses) or the contractile mechanism of muscle fibers. 

These drugs are broadly classified into **[[Centrally Acting Muscle Relaxants - GABA mimetics#GABA Mimetics|GABA mimetics]]**, **Central alpha-2 agonists** (e.g., Tizanidine), and **Mephenesin congeners** (e.g., Carisoprodol, Methocarbamol). All agents in this class possess some degree of [[sedation]] as a side effect.

---

### GABA Mimetics

GABA mimetics exert their antispastic actions by enhancing the inhibitory effects of [[gamma-aminobutyric acid]] (GABA), the primary inhibitory neurotransmitter in the central nervous system.

> [!warning] Diagram Alert
> Flowchart demonstrating the site of action of GABA-A (Diazepam) and GABA-B (Baclofen) receptors on spinal internuncial neurons and motor neurons

#### 1. [[Benzodiazepines]] (Prototype: [[Anticonvulsants|Diazepam]])
Diazepam is the most commonly used benzodiazepine for relieving muscle spasms of almost any origin.

*   **Mechanism of Action:**
    *   Binds to an allosteric site on the **GABAA receptor-chloride channel complex**.
    *   Enhances GABAergic transmission by increasing the *frequency* of chloride channel opening, leading to neuronal hyperpolarization.
    *   Depresses both polysynaptic reflexes and monosynaptic reflexes in the spinal cord which maintain muscle tone.
    *   *Note:* At very high doses, it can also depress transmission at the neuromuscular junction.
*   **Therapeutic Uses:**
    *   Acute muscle spasms secondary to local muscle trauma or sprains.
    *   Spinal injuries and [[cerebral palsy]].
    *   [[Tetanus]] (used to control severe muscle rigidity and spasms).
*   **Adverse Effects:**
    *   Prominent sedation and drowsiness (dose-limiting).
    *   Ataxia and muscle weakness.
    *   [[Anterograde amnesia]] and prolonged reaction time (cognitive impairment with long-term use).
    *   Risk of tolerance and [[drug dependence]].

#### 2. Baclofen
Baclofen is a specific synthetic analog of the inhibitory neurotransmitter GABA, designed to mimic its effects, specifically targeting GABAB receptors.

*   **Mechanism of Action:**
    *   Acts as a selective **GABAB receptor agonist** (a [[G Proteins|G-protein coupled receptor]]).
    *   Produces hyperpolarization of afferent nerve terminals in the spinal cord (via increased potassium efflux or decreased calcium influx).
    *   Depresses both monosynaptic reflexes and polysynaptic reflexes.
    *   Inhibits the release of **substance P** and other excitatory transmitters in the spinal cord, which significantly contributes to its pain relief properties.
    *   *Note:* Normal tendon reflexes are largely unaffected.
*   **Therapeutic Uses:**
    *   First-line agent for severe spasticity associated with [[multiple sclerosis]] and spinal cord injury.
    *   Relieves painful flexor spasms and extensor spasms.
    *   Improves bladder function and bowel function in patients with spinal lesions.
    *   Relief of severe low back pain.
    *   Off-label use: Reduces craving in chronic alcoholics.
*   **Pharmacokinetics & Administration:**
    *   Well absorbed orally. 
    *   Can be administered via an **intrathecal pump** directly into the [[cerebrospinal fluid]] for severe, refractory cerebral palsy or spinal spasticity.
*   **Adverse Effects:**
    *   Drowsiness (milder than diazepam, and tolerance to sedation often develops).
    *   Muscle weakness, ataxia, and dizziness.
    *   Decreases the threshold for [[seizures]] (use with caution in [[epilepsy]]).
*   **Withdrawal Syndrome:**
    *   Must be tapered gradually. **Abrupt withdrawal** can trigger severe rebound symptoms including anxiety, palpitations, [[tachycardia]], muscle spasms, and hallucinations.

#### 3. GABA Analogues ([[Gabapentin]] and Pregabalin)
Though structurally related to GABA, these drugs do not bind directly to GABA receptors. They are frequently grouped with GABA mimetics due to their spasmolytic properties.

*   **Mechanism of Action:**
    *   Bind with high affinity to the **$\alpha_2-\delta_1$ subunit** of voltage-gated calcium channels in the central nervous system.
    *   Reduce calcium influx, thereby inhibiting the exocytosis of excitatory neurotransmitters (like glutamate).
*   **Therapeutic Uses:**
    *   Primarily used for neuropathic pain (e.g., post-herpetic neuralgia, spinal cord injury pain).
    *   Useful spasmolytics in treating muscle spasticity combined with neuropathic pain.
    *   Restless leg syndrome.
*   **Adverse Effects:**
    *   Somnolence, dizziness, and mild ataxia.

---

### Comparative Table: Diazepam vs. Baclofen

| Feature | Diazepam | Baclofen |
| :--- | :--- | :--- |
| **Receptor Target** | GABAA receptor (Chloride channel) | GABAB receptor (G-protein coupled) |
| **Reflexes Inhibited** | Polysynaptic and Monosynaptic | Polysynaptic and Monosynaptic |
| **Effect on Substance P** | None | Inhibits release of substance P |
| **Sedative Properties** | Prominent; dose-limiting | Milder; tolerance develops over time |
| **Tendon Reflexes** | Depressed at high doses | Normal reflexes are largely unaffected |
| **Sudden Withdrawal** | Rebound anxiety, seizures | Hallucinations, tachycardia, severe spasms |
| **Route of Administration** | Oral, IV, IM, Rectal | Oral, Intrathecal route |

---

### Mnemonic for Baclofen Uses & Side Effects
**BACLOFEN**
*   **B** - **B**ladder and **B**owel function improved in spinal lesions
*   **A** - **A**lcohol craving reduction
*   **C** - **C**NS depression (drowsiness, dizziness)
*   **L** - **L**ess sedation compared to Diazepam
*   **O** - **O**ff-label use for severe low back pain
*   **F** - **F**lexor and extensor spasms relieved
*   **E** - **E**xcitatory withdrawal (hallucinations/palpitations if stopped abruptly)
*   **N** - **N**ormal tendon reflexes unaffected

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
