---
status: pending
tags: []
subject: Physiology
topic: Gastro-Intestinal System
up: 605
---

# Enteric Nervous System

### Overview of the Enteric Nervous System

The Enteric Nervous System (ENS) is a highly complex, localized neural network embedded within the wall of the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]. It contains approximately 100 million neurons, which is roughly equal to the number of neurons found in the entire spinal cord or the rest of the [[autonomic nervous system]]. Because of its immense complexity and capacity to function autonomously without central input, the Enteric Nervous System is frequently referred to as the "mini brain" or the "little brain in the gut".

> [!warning] Diagram Alert
> layers of the gastrointestinal tract showing the myenteric and submucosal plexuses within the gut wall

### Anatomical Organization of the Enteric Nervous System

The Enteric Nervous System is primarily organized into two major networks of nerve fibers and ganglia (collections of nerve cell bodies). 

#### 1. Myenteric Plexus (Auerbach's Plexus)
*   **Location:** Situated between the outer longitudinal muscle layer and the middle circular muscle layer of the gut wall. It extends as a linear chain along the entire length of the gastrointestinal tract.
*   **Primary Function:** Primarily responsible for the control of gastrointestinal motility. 
*   **Effects of Stimulation:** When activated, it induces an increase in tonic contraction (muscle tone) of the gut wall, intensifies the amplitude of rhythmic contractions, slightly increases the rate of the rhythm of contraction, and increases the velocity of conduction, leading to more rapid [[peristalsis]].

#### 2. Submucosal Plexus (Meissner's Plexus)
*   **Location:** Located within the submucosa, between the circular muscle layer and the mucosal layer.
*   **Primary Function:** Primarily regulates gastrointestinal secretion, local gastrointestinal blood flow, ion and water transport, and overall epithelial cell function. 

| Feature | Myenteric Plexus | Submucosal Plexus |
| :--- | :--- | :--- |
| **Alternative Name** | Auerbach's Plexus | Meissner's Plexus |
| **Anatomical Location** | Between longitudinal muscle and circular muscle layers | Within the submucosa (between circular muscle and mucosa) |
| **Primary Physiological Role** | Regulates GI motility and peristalsis | Regulates GI secretion, blood flow, and epithelial cell function |

> **💡 Mnemonic to remember the functions of the plexuses:**
> *   **M**yenteric plexus controls **M**otility (Muscle).
> *   **S**ubmucosal plexus controls **S**ecretion (and monitors the local chemical environment).

### Types of Neurons within the Enteric Nervous System

The ENS contains all the requisite elements of a complete [[Examination of the Newborn#Nervous System|nervous system]] to independently process information and execute functions:
*   **Sensory Neurons (Afferents):** Monitor the internal environment of the gut lumen. They respond to changes such as wall distension (stretch), alterations in osmolality, pH levels, and specific chemical or mechanical stimuli.
*   **Interneurons:** Integrate sensory input and relay signals to the appropriate motor pathways.
*   **Motor Neurons (Efferents):** Alter the activities of effector tissues, such as smooth muscle cells, glandular secretory cells, [[Simple diffusion|epithelial cells]], and vascular cells, dictating motility, secretion, and absorption.

### Neurotransmitters of the Gut

Neurons of the Enteric Nervous System release a wide variety of neurotransmitters and neuromodulators. Many of these are identical to those found in the [[central nervous system]].
*   **Excitatory Neurotransmitters:** [[Acetylcholine]] and Substance P are the major excitatory neurotransmitters that stimulate [[smooth muscle contraction]] and secretory activities.
*   **Inhibitory Neurotransmitters:** Vasoactive intestinal polypeptide (VIP), [[Nitric oxide]] (NO), and [[Adenosine Triphosphate|ATP]] are the primary inhibitory transmitters, responsible for the relaxation of intestinal smooth muscle and opening of gastrointestinal sphincters.
*   **Other Mediators:** [[Serotonin]], [[Gamma-Aminobutyric Acid|GABA]], [[Somatostatin]], and [[Catecholamines]] also play critical roles in modulating gut function and blood flow.

### Extrinsic Modulation by the Autonomic Nervous System

Although the Enteric Nervous System can function independently via local short reflexes, it is heavily modulated by the extrinsic autonomic nervous system via long reflexes.

*   **Parasympathetic Nervous System:** 
    *   Supplied predominantly by the vagus nerves (for the upper GI tract down to the proximal colon) and pelvic nerves (for the distal colon and anorectal region).
    *   Preganglionic fibers synapse directly onto the postganglionic neurons located *within* the enteric nerve plexuses. 
    *   **Action:** Parasympathetic stimulation generally *increases* the activity of the Enteric Nervous System, thereby enhancing GI motility and GI secretion.
*   **Sympathetic Nervous System:**
    *   Postganglionic sympathetic fibers originate from prevertebral ganglia (e.g., celiac ganglion, superior mesenteric ganglion) and travel along major [[blood vessels]] to innervate the gut.
    *   They terminate primarily on the neurons of the intrinsic nerve plexuses.
    *   **Action:** Sympathetic stimulation is generally *inhibitory* to GI function. It decreases motor activity (causing relaxation of GI smooth muscle), inhibits secretion, and causes marked vasoconstriction of GI blood vessels. A notable exception is its excitatory effect on gastrointestinal sphincters, promoting their contraction.

### Clinical Application

#### Hirschsprung's Disease (Congenital Aganglionic Megalocolon)
Hirschsprung's disease is a congenital condition characterized by the failure of the Enteric Nervous System to develop normally during fetal life. 
*   **Pathophysiology:** Neural crest cells fail to migrate completely to the distal colon and rectum, resulting in an aganglionic segment that completely lacks the myenteric plexus and submucosal plexus (absence of postganglionic parasympathetic neurons).
*   **Clinical Presentation:** The affected colonic segment remains permanently contracted because it lacks intrinsic inhibitory motor control, leading to severe [[Intestinal Obstruction in neonate|intestinal obstruction]] and massive dilation of the healthy proximal colon (megalocolon). 
*   **Treatment:** Surgical resection of the aganglionic segment.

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
