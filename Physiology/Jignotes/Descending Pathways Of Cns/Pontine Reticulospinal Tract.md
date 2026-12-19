---
status: pending
tags: []
subject: Physiology
topic: Descending Pathways Of Cns
up: 1262
---
# Pontine Reticulospinal Tract

The pontine reticulospinal tract is a major descending motor pathway in the [[central nervous system]] that forms part of the [[Descending Pathways#Medial System Pathways|medial system pathways]] (also known as ventromedial pathways). It plays a critical role in the unconscious regulation of posture, balance, and muscle tone. 

#### Origin and Course
*   **Origin:** The tract arises from neurons located in the medial pontine reticular formation (specifically the pontine reticular nuclei).
*   **Trajectory:** The nerve fibers descend *ipsilaterally* (uncrossed) through the brainstem.
*   **Spinal Cord Location:** The fibers travel downward within the anterior column (or ventral funiculus) of the spinal cord.
*   **Termination:** The fibers terminate primarily on the medial group of interneurons and the medial anterior motor neurons located in the ventral horn of the spinal cord.

> [!warning] Diagram Alert
> cross-section of the spinal cord showing the anterior column location of the pontine reticulospinal tract and its termination on medial anterior motor neurons

#### Functions
*   **Excitatory Motor Output:** The primary function of the pontine reticulospinal tract is to transmit excitatory signals to the spinal cord.
*   **Target Muscles:** It selectively excites [[alpha motor neurons]] and [[gamma motor neurons]] that innervate the axial muscles of the vertebral column and the proximal extensor muscles of the limbs.
*   **Posture Maintenance:** By stimulating these antigravity muscles, the tract supports the body against gravity and maintains an upright posture. 
*   **Reflex Facilitation:** It directly facilitates spinal stretch reflexes in the extensor group of muscles to maintain resting muscle tone.

#### Regulation and Inputs
The pontine reticular nuclei have a very high degree of natural, inherent excitability.
*   **Excitatory Inputs:** The system receives strong excitatory signals from the vestibular nuclei and the deep nuclei of the cerebellum.
*   **Inhibitory Counterbalance:** To prevent excessive muscle tension, the continuous excitatory drive from the pontine reticular system is normally counterbalanced and opposed by inhibitory signals from the [[medullary reticulospinal tract]] (which originates in the medullary reticular system).

> [!warning] Diagram Alert
> flowchart showing the balance of inputs: excitatory vestibular/cerebellar inputs driving the pontine reticular formation vs. descending cortical inputs driving the inhibitory medullary reticular formation

#### Clinical Significance: [[Decerebrate Rigidity]]
*   If the higher brain centers (which typically drive the inhibitory medullary reticular system) are disconnected from the brainstem due to a lesion or transection (e.g., at the midcollicular level), the medullary reticulospinal tract loses its function.
*   The highly excitable pontine reticular system is left unopposed.
*   This results in massive, unregulated excitatory discharge down the pontine reticulospinal tract to the antigravity muscles.
*   **Presentation:** This causes a clinical condition known as decerebrate rigidity or exaggerated standing posture, characterized by rigid extension of all four limbs, arched back, and downward pointing of the toes.

#### Comparison Table: Reticulospinal Tracts

| Feature | Pontine Reticulospinal Tract | Medullary Reticulospinal Tract |
| :--- | :--- | :--- |
| **Origin** | Pontine reticular nuclei (medial pons) | Gigantocellular reticular nucleus (medial medulla) |
| **Spinal Cord Location** | Anterior column (ventral funiculus) | Lateral column (lateral funiculus) |
| **Primary Action** | **Excitatory** | **Inhibitory** |
| **Target Muscles** | Axial muscles and proximal extensor muscles (antigravity muscles) | Same muscles (opposes the pontine tract to regulate tone) |
| **Effect on Stretch Reflex** | Facilitates stretch reflexes | Inhibits stretch reflexes |

*Mnemonic to remember the actions:*
*   **P**ontine **P**romotes **P**osture (Excites Extensors)
*   **M**edullary **M**itigates **M**uscle tone (Inhibits Extensors)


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
