---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 501
---

# Escitalopram

## Overview and Classification
**Escitalopram** is a highly potent, orally active antidepressant medication. It belongs to the class of **[[Selective Serotonin Reuptake Inhibitors]]** (SSRIs). Chemically, it is the pure *S-enantiomer* of the racemic drug **[[citalopram]]** and is generally more potent and selective for the serotonin transporter than its parent compound. 

## Mechanism of Action
* **Primary Action:** Escitalopram selectively binds to and inhibits the **Serotonin transporter** (**SERT**) located on the presynaptic neuronal membrane in the [[central nervous system]].
* **Effect:** This blockade prevents the reuptake of the neurotransmitter **[[Serotonin]]** (5-HT) back into the presynaptic neuron.
* **Result:** It leads to an increased concentration and prolonged presence of serotonin in the synaptic cleft, enhancing postsynaptic serotonergic neurotransmission.
* **Therapeutic Lag:** Like most antidepressants, there is a **therapeutic lag** of 2 to 4 weeks before significant clinical improvement in mood is observed. This delay is attributed to the time required for down-regulation of presynaptic autoreceptors and subsequent neuroplastic changes (e.g., increased synthesis of **brain-derived neurotrophic factor**).

> [!warning] Diagram Alert
> mechanism of action of SSRIs showing blockade of the presynaptic serotonin transporter (SERT) and accumulation of serotonin in the synaptic cleft

## Clinical Indications
**Escitalopram** is prescribed for a variety of psychiatric and mood disorders:
1. **Major Depressive Disorder (MDD):** First-line treatment for acute and maintenance phases of depression.
2. **Generalized Anxiety Disorder (GAD):** Highly effective for chronic anxiety management.
3. **Panic Disorder:** Used to reduce the frequency and severity of panic attacks.
4. **Social Anxiety Disorder (Social Phobia):** Helps alleviate performance and social interaction anxiety.
5. **Obsessive-Compulsive Disorder (OCD):** Often requires higher doses and longer duration for full efficacy.
6. **Posttraumatic Stress Disorder (PTSD):** Used as an adjunct to therapy to manage hyperarousal and mood symptoms.

## Pharmacokinetics
| Parameter | Description |
| :--- | :--- |
| **Route of Administration** | Administered orally; typical adult dose ranges from **10 to 20 mg/day**. |
| **Absorption** | Well-absorbed from the gastrointestinal tract; absorption is unaffected by food. |
| **Metabolism** | Extensively metabolized in the liver. Primarily catalyzed by the cytochrome P450 enzymes **CYP2C19** and **CYP3A4**. |
| **Half-Life ($t_{1/2}$)** | Approximately 27-32 hours, allowing for convenient **once-daily dosing**. |
| **Excretion** | Metabolites are excreted primarily via the kidneys in the urine. |

*(Note: Dosage adjustments may be required in patients who are known poor metabolizers via CYP2C19 or those with severe hepatic impairment.)*

## Adverse Effects
While generally well-tolerated compared to older antidepressants (like Antidepressant Drugs), escitalopram can cause several distinct side effects.

* **Gastrointestinal:** Nausea (most common, often transient), vomiting, and [[Epidemiology & control of acute diarrheal disease|diarrhea]].
* **Sexual Dysfunction:** Highly prevalent. Manifests as **anorgasmia**, delayed ejaculation, and decreased libido.
* **Neurological/Psychiatric:** Insomnia or somnolence, agitation, and **vivid dreams**.
* **Metabolic:** Mild to moderate **weight gain** with long-term use.
* **Cardiac:** Less likely to cause significant QT prolongation compared to citalopram, but caution is still advised at higher doses.
* **Severe/Rare Risks:** 
    * Increased risk of **suicidal thoughts** and behaviors in children, adolescents, and young adults (Black Box Warning).
    * Can precipitate **mania** or hypomania in patients with undiagnosed [[Bipolar Disorder]].
    * Increased risk of upper gastrointestinal bleeding, especially when combined with NSAIDs.

### Mnemonic for SSRI Adverse Effects: **"SSRI"**
* **S**tomach upset (Nausea, diarrhea)
* **S**exual dysfunction (Anorgasmia, delayed ejaculation)
* **R**estlessness / **R**isk of suicide (in youth) / **R**ebound (withdrawal symptoms if stopped abruptly)
* **I**nsomnia / **I**nteractions (risk of Serotonin syndrome)

## Drug Interactions & Contraindications

### 1. Monoamine Oxidase Inhibitors (MAOIs)
* **ABSOLUTELY CONTRAINDICATED** to use escitalopram concurrently with MAOIs (e.g., selegiline, tranylcypromine).
* Co-administration can trigger **Serotonin syndrome**, a potentially fatal condition characterized by the triad of:
  1. **Autonomic instability:** [[Hyperthermia]], [[tachycardia]], diaphoresis.
  2. **Neuromuscular hyperactivity:** [[Clonus]], hyperreflexia, muscle rigidity.
  3. **Mental status changes:** Agitation, confusion, delirium.
* *Clinical Pearl:* A minimum washout period of **14 days** is required when switching between an SSRI and an MAOI.

### 2. Cytochrome P450 Interactions
* Escitalopram is a weak inhibitor of **CYP2D6**. It has a lower risk of pharmacokinetic drug-drug interactions compared to other SSRIs like [[fluoxetine]] or [[paroxetine]].

### 3. Discontinuation Syndrome
* Abrupt cessation of escitalopram can lead to **SSRI discontinuation syndrome**.
* Symptoms include dizziness, electric shock-like sensations ("brain zaps"), lethargy, headache, and nausea.
* *Management:* The dose should be tapered gradually over several weeks when discontinuing therapy.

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
