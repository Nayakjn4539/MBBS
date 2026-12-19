---
status: pending
tags: []
subject: Physiology
topic: Cortical Areas And Commissures
up: 1370
---

# Premotor Area

### Premotor Area (Brodmann Area 6)

The premotor area (or premotor cortex) is a critical higher-order motor control center responsible for the planning, organization, and ideation of complex movement patterns. It works in close coordination with the [[primary motor cortex]] to translate conscious intent into executed muscle actions.

#### Anatomical Location and Organization
*   **Location:** Situated in the frontal lobe, immediately anterior to the primary motor cortex (Brodmann area 4). 
*   **Brodmann Classification:** It primarily corresponds to **Brodmann area 6**, which it shares with the closely related [[supplementary motor area]].
*   **Topographic Organization:** Like the primary motor cortex, the premotor area has a topographical (map-like) organization representing different muscle groups of the body.

> [!warning] Diagram Alert
> diagram showing the lateral view of the cerebral hemisphere indicating the location of the premotor cortex area 6 in relation to the primary motor cortex and Broca's area

#### Key Functions of the Premotor Area
*   **Motor Ideation and Planning:** The premotor cortex is heavily activated during **motor ideation**—the process of thinking about, problem-solving, or reasoning through a movement without physically executing it. 
*   **Anticipation of Tasks:** Prior to a cognitive or motor task, the premotor area increases its activity to produce an internal model of the expected action. This is reflected by significant, localized increases in cerebral blood flow to the region.
*   **Sequential Movements:** It plays a major role in staging and coordinating complex, sequential motor patterns, ensuring movements are smooth and goal-directed.

#### Specialized Regions Within the Premotor Area
**Broca's Area (Motor Speech Area)**
*   **Location:** Found in the lateral portion of the premotor region, immediately anterior to the primary motor cortex and just above the sylvian fissure (typically in the dominant hemisphere).
*   **Function:** Regulates the highly complex premotor neuronal activities required for **word formation** and articulation. 
*   **Pathology:** Damage to this specific premotor zone leads to nonfluent aphasia (or [[motor aphasia]]), rendering a person unable to speak whole words or coordinate vocal utterances, despite having intact vocal cord musculature and language comprehension.

#### Neural Connections (Afferents and Efferents)
To effectively plan and influence movement, the premotor area is part of a vast associative and motor network.

| Pathway Type | Connected Structures | Functional Significance |
| :--- | :--- | :--- |
| **Inputs (Afferents)** | [[Thalamus]], Somatosensory Cortex | Receives sensory feedback and relayed information to guide and adjust planned motor sequences based on spatial and tactile awareness. |
| **Outputs (Efferents)** | Primary Motor Cortex (Brodmann area 4) | Sends planned motor programs directly to the primary motor cortex for the execution of discrete muscle movements. |
| **Outputs (Efferents)** | Spinal Cord | Direct projections via the corticospinal tract to influence spinal motor neurons. |
| **Outputs (Efferents)** | [[Basal Ganglia]] (e.g., Striatum) | Forms a critical neuroanatomical loop for the cognitive planning of sequential and parallel motor patterns. |
| **Outputs (Efferents)** | [[Cerebellum]] (via pontine nuclei) | Projects to the basilar pontine nuclei, which relay signals to the cerebellum to aid in the timing, damping, and precision of movements. |
| **Outputs (Efferents)** | [[Frontal Eye Field]] (Brodmann area 8) | Supplies input to control voluntary, saccadic eye movements and eye fixation. |

#### Clinical Significance
*   **Motor Apraxia:** Lesions or damage to the premotor area generally do not cause overt paralysis (which is seen in primary motor cortex lesions) but rather result in an inability to perform learned, complex motor tasks—a condition known as [[apraxia]].
*   **Vascular Supply and Stroke:** The area is primarily supplied by the middle cerebral artery (MCA) and the anterior cerebral artery (ACA). Ischemic events in these vascular territories can severely disrupt motor planning and speech production. 

> **Mnemonic:** 
> **PRE-motor** **PRE-pares** the programs! 
> (The **P**remotor cortex **P**lans, **R**easons, and **E**stablishes the motor sequences before the Primary motor cortex executes them).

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
