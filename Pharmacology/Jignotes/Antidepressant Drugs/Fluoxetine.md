---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 496
---

# Fluoxetine

Fluoxetine is a prototype medication belonging to the class of [[Selective Serotonin Reuptake Inhibitors]] (SSRIs). It is one of the most widely prescribed first-line Typical Antidepressants used in the management of mood and anxiety disorders. 

#### Mechanism of Action
*   **Target:** Fluoxetine selectively binds to and inhibits the serotonin transporter (SERT) located on the presynaptic neuronal membrane.
*   **Action:** By inhibiting SERT, it blocks the reuptake of [[serotonin]] (5-hydroxytryptamine or 5-HT) from the [[synaptic cleft]] back into the presynaptic neuron.
*   **Result:** This leads to a prolonged and increased concentration of serotonin in the synapse, which enhances serotonergic neurotransmission and ultimately leads to beneficial downstream gene transcription responses (like increased brain-derived neurotrophic factor or BDNF).

> [!warning] Diagram Alert
> Flowchart showing the presynaptic neuron releasing serotonin, the SERT transporter being blocked by Fluoxetine, and the resulting accumulation of serotonin in the synaptic cleft interacting with postsynaptic 5-HT receptors.

#### Pharmacokinetics
Fluoxetine possesses unique pharmacokinetic properties that distinguish it from other SSRIs:
*   **Half-life:** It is the **longest-acting SSRI**. The parent drug has a prolonged plasma half-life of 24–96 hours.
*   **Active Metabolite:** It undergoes hepatic metabolism to form an active metabolite, norfluoxetine, which has an extremely long half-life and extends the duration of action to 7–10 days.
*   **Enzyme Inhibition:** It is a potent inhibitor of hepatic [[cytochrome P450]] enzymes, specifically the CYP2D6 isoenzyme. 

#### Clinical Indications
Fluoxetine is utilized across a broad spectrum of psychiatric and neurological conditions:
*   **Major depressive disorder (MDD):** First-line therapy for classical and atypical depression.
*   **Anxiety disorders:** Including generalized anxiety disorder and social anxiety.
*   **Obsessive-compulsive disorder (OCD):** Highly effective in reducing compulsive behaviors.
*   **Posttraumatic stress disorder (PTSD)**.
*   **[[Bulimia nervosa]]:** Helps reduce compulsive eating and binge-purge cycles.
*   **[[Premenstrual syndrome]] (PMS) / Premenstrual dysphoric disorder (PMDD)**.
*   **Cataplexy:** Used off-label to prevent sudden loss of muscle tone associated with [[narcolepsy]].

#### Adverse Effects
Fluoxetine is generally better tolerated than older antidepressants like Antidepressant Drugs (Antidepressant Drugs), as it lacks significant antimuscarinic, antihistaminic, and alpha-blocking side effects. However, it presents its own distinct side effect profile:

| System / Category | Specific Adverse Effects |
| :--- | :--- |
| **Central Nervous System** | Insomnia, agitation, nervousness, and vivid dreams. *Note: Unlike TCAs, fluoxetine causes minimal to no sedation and is more activating/agitating.* |
| **Gastrointestinal** | Nausea, vomiting, diarrhea, and decreased appetite. |
| **Sexual Function** | [[Erectile dysfunction]], delayed ejaculation, and anorgasmia. |
| **Psychiatric** | Transient increase in anxiety during initial therapy; increased risk of suicidal thoughts and behavior in adolescents and young adults. |
| **Metabolic** | Typically weight-neutral or causes mild weight loss initially (unlike the weight gain commonly seen with TCAs). |

#### Drug Interactions and Contraindications
Due to its pharmacokinetic profile, fluoxetine is highly prone to drug-drug interactions.

1.  **Monoamine Oxidase Inhibitors (MAOIs):** 
    *   **Absolute Contraindication:** Co-administration of fluoxetine with MAOIs (e.g., phenelzine, selegiline) can cause fatal serotonin syndrome. 
    *   **Washout Period:** Because of the exceptionally long half-life of fluoxetine and its active metabolite norfluoxetine, a prolonged **washout period of at least 4 to 6 weeks** is mandatory after stopping fluoxetine before starting an MAOI.
2.  **CYP2D6 Substrates:** 
    *   Since fluoxetine strongly inhibits CYP2D6, it can dangerously elevate the plasma concentrations of other drugs metabolized by this pathway, such as Tricyclic antidepressants, certain antipsychotic drugs, and specific beta blockers.

#### Mnemonic
**Mnemonic for SSRI Side Effects: "SSRI"**
*   **S** - Serotonin syndrome & Sexual dysfunction
*   **S** - Stomach issues (Nausea, diarrhea)
*   **R** - Restlessness / Agitation 
*   **I** - Insomnia (Especially with **Flu**oxetine, which lasts long like the **Flu**)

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
