---
status: pending
tags: []
subject: Physiology
topic: Local Hormones
up: 974
---

# Serotonin

### Serotonin (5-Hydroxytryptamine)

Serotonin, chemically known as **5-hydroxytryptamine (5-HT)**, is an important local hormone, [[Neurotransmitter Exocytosis|neurotransmitter]], and neuromodulator that exerts widespread physiological effects across multiple organ systems. Due to its high concentration in the intestines, it is also historically referred to as **enteramine**.

#### Source and Distribution
Serotonin is widely distributed in various mammalian tissues, predominantly found in:
*   **[[Right-Sided Heart Failure#Gastrointestinal Tract|Gastrointestinal tract]] (GIT):** Contains the highest concentration of the body's serotonin, specifically within the enterochromaffin cells and the myenteric plexus.
*   **[[Central Nervous System]] (CNS):** Concentrated in the Adrenal Gland, brainstem (specifically the midline raphe nuclei), and the [[limbic system]].
*   **[[Blood]]**: Present in high amounts within [[platelets]] and [[basophils]]. 

#### Synthesis and Metabolism
Serotonin is synthesized from the essential amino acid [[tryptophan]] in a two-step enzymatic process.

1.  **Synthesis**:
    *   Tryptophan is converted to **5-hydroxytryptophan** by the enzyme *tryptophan hydroxylase* (the rate-limiting step).
    *   5-hydroxytryptophan is then decarboxylated to form **[[Serotonin|5-hydroxytryptamine]]** (Serotonin) by the enzyme *5-hydroxytryptophan decarboxylase* (also known as aromatic L-amino acid decarboxylase).
2.  **Metabolism**:
    *   Serotonin is primarily metabolized by the mitochondrial enzyme **Monoamine oxidase (MAO)** into **5-hydroxyindole acetaldehyde**.
    *   It is taken up from the [[synaptic cleft]] back into the nerve terminal via a specific **5-HT transporter** for recycling or degradation.

> [!warning] Diagram Alert
> Flowchart depicting the synthesis of serotonin from tryptophan and its subsequent metabolism by MAO

#### Serotonin Receptors
Serotonin exerts its diverse physiological functions by binding to specific [[Serotonin#Serotonin Receptors|serotonin receptors]]. There are seven main families of receptors (**5-HT1 to 5-HT7**).

| Receptor Family | Receptor Type | Mechanism of Action / Characteristics |
| :--- | :--- | :--- |
| **5-HT1, 5-HT2, 5-HT4, 5-HT5, 5-HT6, 5-HT7** | [[G-protein coupled receptors]] (GPCRs) | Modulate intracellular second messengers (e.g., cAMP, IP3, and DAG). |
| **5-HT3** | Ligand-gated ion channel | Allows influx of cations; mediates fast excitatory responses (e.g., in the area postrema inducing vomiting). |

#### Physiological Actions

**1. Cardiovascular System**
*   **Vasoconstriction:** Acting locally, serotonin produces profound constriction of [[blood vessels]].
*   **Platelet aggregation:** It facilitates platelet clumping and aggregation, primarily mediated via **5-HT2A receptors**. Both actions are critical for temporary [[hemostasis]] following vascular injury.
*   **Heart Rate:** Can produce [[tachycardia]].

**2. Respiratory System**
*   **Bronchoconstriction:** Serotonin increases bronchial tone via **5-HT2A receptors**. In susceptible individuals, such as asthmatic patients, it can induce an acute attack of [[bronchial asthma]].
*   **Ventilation:** It directly stimulates the rate of respiration.

**3. Gastrointestinal System**
*   **Intestinal motility:** Serotonin is a potent stimulator of gastrointestinal smooth muscle. It increases gut motility and secretions, which can result in [[Epidemiology & control of acute diarrheal disease|diarrhea]] when released in excess.

**4. Central Nervous System**
*   **Mood and Behavior:** Acts as a powerful **mood elevator**. Serotonergic fibers from the raphe nuclei project extensively to the neocortex and limbic system.
*   **Sleep-Wake Cycle:** Regulates the [[circadian rhythm]] heavily through projections to the [[suprachiasmatic nucleus]]. Serotonin neurons are most active during the awake state, less active during slow wave sleep, and silent during REM sleep. It suppresses sleep and maintains wakefulness.
*   **Pain Modulation:** Serotonergic fibers descending from the brainstem to the dorsal horn of the spinal cord inhibit the transmission of pain impulses. It is a major component of the **[[endogenous analgesia system]]**.
*   **Pituitary Hormones:** Stimulates the secretion of [[prolactin]] from the anterior pituitary.
*   **Vomiting Reflex:** Activation of 5-HT3 receptors in the area postrema strongly induces emesis (vomiting).

#### Clinical and Applied Aspects

*   **Antidepressants:** Drugs that inhibit the reuptake of serotonin (e.g., **[[Selective Serotonin Reuptake Inhibitors]]** or SSRIs like [[fluoxetine]]) increase synaptic 5-HT levels and are highly effective in treating depression and anxiety.
*   **Hallucinogens and Euphoria:** Drugs like **LSD** (a 5-HT2 agonist) and **MDMA** (Ecstasy) produce euphoria, hallucinations, and altered states of consciousness by massively releasing serotonin or mimicking its action in the brain.
*   **[[Stomach - Carcinoid Syndrome|Carcinoid Syndrome]]:** Abnormal endocrine tumors (e.g., [[Neuroendocrine Neoplasms#Carcinoid Tumors|carcinoid tumors]] of the gut) secrete massive amounts of serotonin, leading to a syndrome characterized by flushing, severe diarrhea, bronchospasm, and right-sided [[heart failure]].
*   **Antiemetics:** [[5-HT3 Antagonists as Antiemetic-Prokinetics#5-HT3 Receptor Antagonists|5-HT3 receptor antagonists]] are commonly used to prevent nausea and vomiting induced by [[Chemotherapy of Multi-bacillary Leprosy|chemotherapy]].

> **Mnemonic for Serotonin Functions: "SEROTONIN"**
> **S**leep/Circadian rhythm regulation
> **E**mesis (Vomiting via 5-HT3)
> **R**espiratory constriction (Bronchospasm)
> **O**bstetrical/Pro-lactation (Stimulates prolactin)
> **T**hrombocyte aggregation (Platelets)
> **O**utput of GI tract (Increases motility/diarrhea)
> **N**ociception (Inhibits pain pathways)
> **I**nternal mood elevator (Antidepressant)
> **N**arrowing of blood vessels (Vasoconstriction)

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
