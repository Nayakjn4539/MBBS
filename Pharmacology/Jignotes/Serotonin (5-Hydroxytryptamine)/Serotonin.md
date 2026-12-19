---
status: pending
tags: []
subject: Pharmacology
topic: Serotonin (5-Hydroxytryptamine)
up: 129
---

# Serotonin

### Serotonin ([[Serotonin|5-Hydroxytryptamine]])

#### Location and Distribution
*   Approximately 95% of the body's total serotonin is found in the periphery, predominantly synthesized and stored in the enterochromaffin cells of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].
*   It is also highly concentrated in the cytoplasmic granules of circulating [[platelets]]. Note that platelets do not possess the enzymes to synthesize serotonin; instead, they accumulate it from the plasma via an active transport system as they circulate through the intestinal circulation.
*   In the [[central nervous system]] (CNS), serotonin acts as a neurotransmitter and is localized mainly within the raphe nuclei of the brainstem.

#### Synthesis
Serotonin is an amine synthesized from the essential amino acid L-tryptophan in a two-step enzymatic process.

1.  **Hydroxylation (Rate-Limiting Step):**
    *   L-tryptophan is converted to L-5-hydroxytryptophan by the enzyme tryptophan hydroxylase.
    *   This reaction is the rate-limiting step in the synthesis pathway and requires molecular oxygen and tetrahydrobiopterin as essential cofactors.
    *   Tryptophan hydroxylase is exclusively expressed in serotonin-producing cells.
2.  **Decarboxylation:**
    *   L-5-hydroxytryptophan is rapidly decarboxylated to form 5-hydroxytryptamine (5-HT or serotonin) by the ubiquitous enzyme L-aromatic amino acid decarboxylase.
    *   This step requires [[vitamin B6]] (pyridoxal phosphate) as a necessary cofactor.

> [!warning] Diagram Alert
> Flowchart of Serotonin Synthesis starting from L-tryptophan to 5-Hydroxytryptamine including specific enzymes and cofactors

**Mnemonic:** *To remember the synthesis pathway:*
**Try** **H**iding **5** **H**appy **T**houghts
*   **Try** = [[Tryptophan]]
*   **H**iding = Hydroxylase (Tryptophan hydroxylase)
*   **5** = 5-Hydroxytryptophan
*   **Happy** = L-aromatic amino acid decarboxylase
*   **Thoughts** = 5-Hydroxytryptamine (Serotonin)

#### Storage
*   Following its synthesis in neurons, serotonin is actively transported into and stored within presynaptic synaptic vesicles.
*   This vesicular storage protects the neurotransmitter from premature intracellular degradation by cytoplasmic enzymes and ensures a ready, concentrated supply for release.

#### Release
*   **Neuronal Release:** In response to an [[action potential]] reaching the nerve terminal, voltage-sensitive calcium channels open. The resulting influx of intracellular calcium triggers the fusion of synaptic vesicles with the presynaptic cell membrane, releasing serotonin into the [[synaptic cleft]] via [[exocytosis]].
*   **Peripheral Release:** In the gastrointestinal tract, mechanical stretching of the gut wall (e.g., from a food bolus) and efferent vagal stimulation trigger the release of serotonin from the enterochromaffin cells. In the bloodstream, platelets release their stored serotonin when they undergo platelet aggregation.

#### Reuptake and Termination of Action
*   The primary mechanism for terminating the physiological action of serotonin is its rapid reuptake from the synaptic cleft back into the presynaptic neuron.
*   This reuptake process is mediated by a specific, high-affinity membrane transport protein known as the serotonin transporter (SERT).
*   Once re-internalized into the cytoplasm, serotonin can either be repackaged into synaptic vesicles for future use or degraded by intracellular enzymes.
*   **Clinical Correlation:** Drugs such as [[selective serotonin reuptake inhibitors]] (SSRIs) (e.g., fluoxetine) and Antidepressant Drugs (Antidepressant Drugs) specifically block the SERT. This inhibition prevents reuptake, thereby prolonging the duration and increasing the concentration of serotonin available in the synaptic space.

#### Metabolism
Any free serotonin in the cytoplasm that is not protected within storage vesicles is rapidly inactivated by enzymatic degradation.
*   **Oxidative Deamination:** The primary metabolic pathway begins with the oxidative deamination of serotonin, catalyzed predominantly by the mitochondrial enzyme monoamine oxidase A (MAO-A).
    *   This reaction converts serotonin into the highly reactive intermediate compound 5-hydroxyindole acetaldehyde.
*   **Oxidation:** The vast majority of the 5-hydroxyindole acetaldehyde is subsequently dehydrogenated (oxidized) by the enzyme aldehyde dehydrogenase to form the stable acid [[5-hydroxyindoleacetic acid]] (5-HIAA).
*   **Reduction (Minor Pathway):** A smaller fraction of the intermediate aldehyde is reduced by aldehyde reductase to form the alcohol 5-hydroxytryptophol.
*   **Excretion:** 5-HIAA is the major inactive metabolite of serotonin and is excreted from the body in the urine.
*   **Clinical Marker:** The measurement of urinary 5-HIAA levels serves as a valuable clinical diagnostic indicator of overall serotonin turnover in the body. It is particularly useful in the diagnosis and monitoring of [[Neuroendocrine Neoplasms#Carcinoid Syndrome|carcinoid syndrome]], a condition characterized by neuroendocrine tumors that secrete massive amounts of serotonin.

> [!warning] Diagram Alert
> Flowchart of Serotonin metabolism showing conversion to 5-HIAA via MAO-A and Aldehyde Dehydrogenase

**Mnemonic:** *To remember the main metabolic product:*
**S**erotonin **M**eets **M**AO to say **HIAA**
*   **S**erotonin
*   **M**eets **M**AO = Monoamine oxidase
*   **HIAA** = 5-hydroxyindoleacetic acid (5-HIAA)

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
