---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 787
---

# Pathophysiology of Emesis

Emesis (vomiting) and the accompanying sensation of nausea are protective reflexes designed to rid the stomach and intestine of toxic substances and prevent further ingestion. The pathophysiology of vomiting is a complex, highly coordinated process involving multiple central and peripheral neural pathways.

#### 1. The Central Control Centers
The act of vomiting is regulated by specific areas located in the medulla oblongata and the brainstem. 

*   **Vomiting centre (or Emesis center):** 
    *   Located in the lateral reticular formation of the medulla oblongata.
    *   It serves as the central coordinating mechanism for the physical act of vomiting.
    *   It receives afferent inputs from the chemoreceptor trigger zone, nucleus tractus solitarius, higher cortical centers, and the [[vestibular apparatus]].
*   **Chemoreceptor trigger zone (CTZ):**
    *   Located bilaterally in the area postrema on the floor of the fourth ventricle.
    *   **Crucial Feature:** It lacks a functional Blood-Brain Barrier. This allows it to constantly monitor the blood and [[cerebrospinal fluid]] (CSF) for blood-borne drugs, circulating toxins, hormones, and other emetogenic substances. 
*   **Nucleus tractus solitarius (NTS):**
    *   Located adjacent to the CTZ.
    *   Acts as a major relay station for afferent sensory impulses arriving via the vagus nerve and sympathetic nerves from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] and other viscera.

> [!warning] Diagram Alert
> Flowchart demonstrating the central and visceral structures involved in the pathophysiology of emesis, showing afferent inputs from the GI tract, cerebral cortex, vestibular apparatus, and CTZ converging on the vomiting center in the medulla

#### 2. Afferent Pathways Triggering Emesis
Vomiting can be triggered by various stimuli traveling through distinct pathways:

*   **Peripheral/Visceral Pathway (Gastrointestinal tract):**
    *   Stimuli: Ingested toxins, cytotoxic drugs, radiation, or GI irritation.
    *   Mechanism: These irritants cause local enterochromaffin cells in the gastric mucosa to release massive amounts of [[serotonin]] (5-HT) and substance P.
    *   Transmission: Serotonin binds to 5-HT3 receptors on the extrinsic primary afferent neurones (vagal and splanchnic afferents) of the [[enteric nervous system]]. The impulses are then relayed to the nucleus tractus solitarius and the CTZ.
*   **Vestibular Pathway (Vestibular apparatus):**
    *   Stimuli: Motion sickness or inner ear diseases (e.g., labyrinthitis).
    *   Mechanism: Impulses from the inner ear travel via the vestibular nuclei directly to the CTZ and the vomiting centre.
*   **Higher Cortical Centers (Cerebral cortex):**
    *   Stimuli: Repulsive sights, foul smells, severe pain, or psychological factors (e.g., anticipatory nausea associated with chemotherapy).
    *   Mechanism: Direct descending pathways from the cortex stimulate the vomiting centre.
*   **Direct Chemical Stimulation:**
    *   Stimuli: Systemic drugs (e.g., opioids, chemotherapeutic agents), uremia, or hypoxia.
    *   Mechanism: Direct activation of the unprotected chemoreceptor trigger zone.

#### 3. Key Neurotransmitters and Receptors
Various neurotransmitters and their specific receptors are clustered in the emetogenic regions. Targeting these receptors forms the pharmacological basis of antiemetic therapy.

| Anatomical Region | Major Receptors Present | Key Neurotransmitters Involved |
| :--- | :--- | :--- |
| **Chemoreceptor trigger zone (CTZ)** | D2, 5-HT3, NK1, M1, CB1, Opioid | [[Dopamine Precursor - Levodopa\|Dopamine]], Serotonin, Substance P, [[Acetylcholine]] |
| **Vomiting centre** | M1, H1, 5-HT3, NK1 | Acetylcholine, [[Histamine]], Serotonin, Substance P |
| **Vestibular nuclei** | M1, H1 | Acetylcholine, Histamine |
| **Gastrointestinal tract** | 5-HT3 | Serotonin |

> **Mnemonic for Key Emetic Receptors:**
> **M**y **H**ead **D**oes **S**pin **N**ow!
> *   **M** = **M**uscarinic (M1)
> *   **H** = **H**istamine (H1)
> *   **D** = **D**opamine (D2)
> *   **S** = **S**erotonin (5-HT3)
> *   **N** = **N**eurokinin (NK1)

#### 4. The Motor Response (The Act of Vomiting)
Once the vomiting centre reaches its threshold of stimulation, it orchestrates a complex sequence of autonomic and somatic motor responses:

1.  **Nausea Phase:** Characterized by reduced gastric tone, decreased normal peristalsis, and autonomic symptoms (sweating, salivation, pallor).
2.  **Preparatory Phase:** The fundus and body of the stomach, the [[lower esophageal sphincter]], and the esophagus undergo profound relaxation. 
3.  **Retrograde Contraction:** The [[Parts of GI System|duodenum]] and pyloric stomach contract in a retrograde manner to push contents into the upper stomach.
4.  **Airway Protection:** The glottis closes tightly to prevent pulmonary aspiration, and the soft palate elevates to block the nasopharynx.
5.  **Expulsion Phase:** Rhythmic, forceful contractions of the diaphragm (moving downward) and the abdominal muscles severely compress the stomach. This massive increase in intra-abdominal pressure powerfully evacuates the gastric contents upward through the relaxed esophagus and out of the mouth.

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
