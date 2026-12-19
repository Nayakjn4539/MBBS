---
status: pending
tags: []
subject: Pharmacology
topic: Skeletal Muscle Relaxants
up: 359
---

# Centrally Acting Muscle Relaxants - Benzodiazepines

Benzodiazepines (BZDs) are a major class of [[centrally acting muscle relaxants]] that reduce skeletal muscle tone by their action on the central nervous system. They are widely used for managing both acute and chronic muscle spasms.

#### Prototype Drug
*   **[[Anticonvulsants|Diazepam]]** is the most commonly used benzodiazepine for muscle relaxation. 

#### Mechanism of Action
*   **Target Receptor:** Benzodiazepines act as positive allosteric modulators at **GABAA receptors** (which are ligand-gated chloride ion channels) in the central nervous system.
*   **GABAergic Enhancement:** They enhance GABAergic neurotransmission, increasing the frequency of chloride channel openings, which leads to hyperpolarization and reduced neuronal excitability.
*   **Reflex Inhibition:** They depress **polysynaptic reflexes** in the spinal cord and exert supraspinal actions that maintain muscle tone.
*   **Presynaptic Inhibition:** Diazepam also enhances presynaptic inhibition in the spinal cord.

#### Pharmacological Characteristics
*   **Muscle Relaxation vs. Voluntary Power:** They decrease abnormally elevated muscle tone and spasticity without significantly reducing voluntary motor power.
*   **Accompanying Effects:** Apart from muscle relaxation, they possess prominent **sedative properties**, **anxiolytic properties**, and **anticonvulsant properties**.
*   **Low Therapeutic Index for Spasticity:** The muscle relaxant-to-sedative activity ratio is low. Therefore, the dose required to achieve adequate muscle relaxation is often limited by the onset of significant sedation.

#### Therapeutic Uses
Benzodiazepines are useful in a variety of conditions associated with elevated muscle tone:
*   **Acute Muscle Spasms:** Used for the relief of painful muscle spasms due to local muscle trauma, joint injury, or sprain. They are frequently combined with [[Teratology and prescribing in pregnancy#Analgesics|analgesics]] or NSAIDs (NSAIDs) for rheumatic disorders.
*   **Spasticity:** Highly effective in treating chronic spasticity caused by upper motor neuron lesions and degenerative neurological disorders, such as:
    *   **[[Multiple sclerosis]]**
    *   **[[Cerebral palsy]]**
    *   **Spinal cord injury** (e.g., paraplegia, hemiplegia)
*   **[[Tetanus]]:** Intravenous diazepam (often in higher doses of 10–40 mg) is particularly valuable and life-saving in controlling the severe, painful muscle spasms and convulsions of tetanus.
*   **Anxiety-Induced Spasms:** Used to relieve muscle tension and aches that are secondary to anxiety disorders and psychological stress.

#### Dosage and Administration
*   **Oral Dosing:** Therapy is usually initiated with a low dose (e.g., 4 to 5 mg/day or TDS) to minimize sedation, and the dose is gradually titrated upwards as tolerated by the patient.

#### Adverse Effects and Limitations
While well-tolerated in terms of gastric irritation, their use as muscle relaxants is hampered by several drawbacks:
*   **CNS Depression:** [[Sedation]], drowsiness, lethargy, confusion, and ataxia are very common side effects.
*   **Psychomotor Impairment:** They can impair cognitive functions and psychomotor skills (e.g., driving).
*   **Abuse Potential:** Benzodiazepines carry a high risk of [[drug abuse]], tolerance, and physical dependence with chronic use.
*   **Respiratory Depression:** High doses or combination with other CNS depressants (like opioids or alcohol) can lead to dangerous respiratory depression.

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
