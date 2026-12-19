---
status: pending
tags: []
subject: Physiology
topic: Sensation Of Pain, Itch And Temperature
up: 1175
---

# Visceral Pain

Visceral pain refers to the pain originating from the internal organs of the abdomen and chest. Due to its unique characteristics, pathways, and clinical manifestations, it is critically important for diagnosing visceral inflammation, infectious disease, and other internal ailments.

#### Characteristics of Visceral Pain
*   **Quality:** It is typically described as dull, aching, nauseating, burning (e.g., [[Peptic Ulcer Disease|peptic ulcer]]), or anginal (e.g., coronary ischemia). If highly intense, it may occasionally feel sharp or penetrating.
*   **Localization:** It is highly diffuse and poorly localized. This is due to the low density of [[nociceptors]] in the viscera and extensive branching in pain pathways.
*   **Diffuse vs. Localized Damage:** Highly localized tissue damage (like cleanly cutting the gut in half) seldom causes severe pain. However, diffuse stimulation of pain nerve endings throughout a viscus (such as global [[Acute Limb ischemia|ischemia]]) causes excruciating pain.
*   **Autonomic Symptoms:** It is frequently accompanied by severe autonomic symptoms such as nausea, vomiting, sweating, pallor, and fluctuations in [[blood pressure]].
*   **Fiber Type:** Essentially all true visceral pain from the thoracic cavity and [[Peritoneal Fluid|abdominal cavity]] is transmitted via type C pain fibers, which conduct the slow, chronic, suffering type of pain.

#### Causes and Stimuli for Visceral Pain
Unlike the skin, which is sensitive to cuts and burns, the viscera are primarily sensitive to specific stimuli that threaten the entire organ.

*   **Ischemia:** Lack of blood flow causes accumulation of acidic metabolic end products (like [[Lactic Acid Formation|lactic acid]]) or tissue-degenerative products (like [[bradykinin]] and proteolytic enzymes) that strongly stimulate pain nerve endings.
*   **Chemical Damage:** Damaging substances leaking from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] (e.g., acidic gastric juice from a ruptured ulcer) cause widespread digestion of the visceral peritoneum, leading to severe pain.
*   **Spasm of Smooth Muscle:** Spasms in a hollow viscus (e.g., intestinal colic) cause mechanical stimulation of receptors and compress blood vessels, leading to secondary ischemia. 
*   **Overdistention:** Extreme overfilling of a hollow viscus stretches the tissues and can collapse encircling blood vessels, promoting ischemic pain.
*   **Stretching:** Stretching of the connective tissue surrounding or within the viscus triggers pain receptors.

> **Mnemonic for Causes of Visceral Pain: SCIDS**
> **S**pasm 
> **C**hemical irritation
> **I**schemia
> **D**istention
> **S**tretching

*Note on Insensitive Viscera:* A few visceral areas are entirely insensitive to pain, including the parenchyma of the liver and the [[alveoli]] of the [[Anantomical development of lungs|lungs]]. However, the surrounding structures like the liver capsule, bile ducts, bronchi, and parietal pleura are extremely sensitive.

#### Receptors and Afferent Pathways
*   **Nociceptors:** Visceral pain is detected by free nerve endings similar to those in somatic structures, but they are far less numerous.
*   **Transmission Pathways:** Afferent fibers carrying visceral pain travel alongside autonomic fibers (sympathetic nerves and parasympathetic nerves).
*   **Cell Bodies:** Located in the dorsal root ganglia and homologous cranial nerve ganglia.
*   **Cranial Nerves:** The vagus nerve, [[glossopharyngeal nerve]], and [[facial nerve]] carry pain from structures like the esophagus, stomach, and proximal colon to the nucleus of solitary tract (NTS) in the brainstem.
*   **Spinal Nerves:** Pain from abdominal viscera typically accompanies sympathetic fibers, while pain from pelvic structures accompanies lumbosacral roots.

#### Visceral Pain vs. Parietal Pain
When an inflammatory disease affects a viscus, the process frequently spreads to the overlying parietal peritoneum, parietal pleura, or pericardium. 
*   **True Visceral Pain:** Transmitted via autonomic nerve bundles, generalized, and often referred to distant surface areas of the body.
*   **Parietal Pain:** Parietal surfaces have an extensive somatic pain innervation from peripheral spinal nerves. Pain is sharp, piercing, and highly localized directly over the inflamed area.

**Clinical Example: Dual Transmission in Appendicitis**
Pain from an inflamed appendix presents in two distinct phases due to dual transmission:
1.  *Visceral Phase:* Impulses pass through visceral sympathetic pain fibers to spinal segments T10-T11, causing diffuse, aching, cramping pain referred to the umbilicus.
2.  *Parietal Phase:* As the inflamed appendix touches the abdominal wall, somatic pain impulses originate in the parietal peritoneum, causing sharp, localized pain in the right lower quadrant.

#### Referred Pain
Referred pain occurs when pain originating in a visceral organ is perceived in a somatic structure (like the skin or muscle) that is often far away from the affected organ.

##### Common Patterns of Referral
Visceral pain is typically referred to the dermatomal segment from which the organ originated in the embryo.
| Organ | Embryonic Origin | Clinical Site of Referred Pain |
| :--- | :--- | :--- |
| **[[Heart]]** | Neck and upper thorax (C3-T5) | Side of the neck, over the shoulder, pectoral muscles, down the left arm, and substernal area. |
| **Stomach** | Thoracic segments (T7-T9) | Anterior epigastrium above the umbilicus. |
| **[[Bilirubin Metabolism\|Gallbladder]]** | Diaphragmatic origin sharing | Tip of the right shoulder (irritation of the diaphragm stimulates the phrenic nerve). |

##### Theories of Referred Pain
1.  **Convergence-Projection Theory:** The most widely accepted mechanism. Visceral pain fibers and somatic pain fibers from the skin converge onto the exact same second-order neurons in the dorsal horn of the spinal cord. When visceral fibers are intensely stimulated, the brain misinterprets the signal as originating from the somatic structure (skin) because both pathways share the same spinothalamic tract ascending to the [[thalamus]] and somatosensory cortex.
2.  **Dermatomal Theory:** Pain is referred specifically to structures developing from the same embryonic segment (dermatome).
3.  **Facilitation Theory:** Incoming visceral pain impulses lower the threshold of somatic pain neurons in the spinal cord, amplifying minor somatic signals into painful sensations.

> [!warning] Diagram Alert
> Flowchart or schematic of the Convergence-Projection Theory, demonstrating a visceral afferent and a somatic (skin) afferent synapsing onto the same second-order projection neuron in the spinal cord dorsal horn.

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
