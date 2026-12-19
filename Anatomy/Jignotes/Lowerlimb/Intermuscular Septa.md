---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb
up: 768
---
# Intermuscular Septa

### Intermuscular Septa of the Lower Limb

> [!warning] Diagram Alert
> transverse cross-section of the thigh and leg showing intermuscular septa dividing them into muscular compartments

In the lower limb, the [[Deep fascia]] forms a tough, inelastic sleeve around the musculature. It sends inward fibrous extensions known as intermuscular septa that fuse with the periosteum of the underlying bones. These septa divide the limb into distinct muscular compartments, each typically housing a synergistic group of muscles with a shared nerve and blood supply.

#### Intermuscular Septa of the Thigh
The deep fascia of the thigh, known as the [[Fascia lata]], sends three distinct intermuscular septa inward to attach to the Linea aspera of the [[Femur]]. This divides the thigh into three compartments: anterior, medial, and posterior.

*   **Lateral Intermuscular Septum:**
    *   **Characteristics:** The strongest and thickest of the three septa.
    *   **Location:** Extends from the deep surface of the fascia lata to the lateral lip of the linea aspera.
    *   **Function:** Separates the anterior (extensor) compartment from the posterior (flexor) compartment.
*   **Medial Intermuscular Septum:**
    *   **Characteristics:** Thinner and less robust than the lateral septum.
    *   **Location:** Extends from the fascia lata to the medial lip of the linea aspera.
    *   **Function:** Separates the anterior (extensor) compartment from the medial (adductor) compartment.
*   **Posterior Intermuscular Septum:**
    *   **Characteristics:** Very thin, loose, and poorly defined.
    *   **Location:** Extends from the fascia lata to the posterior aspect of the linea aspera.
    *   **Function:** Separates the medial (adductor) compartment from the posterior (flexor) compartment.

**Table: Compartments of the Thigh**

| Compartment | Separating Septa | Major Muscle Group | Primary Nerve Supply |
| :--- | :--- | :--- | :--- |
| **Anterior** | Medial & Lateral Septa | Extensors (Quadriceps femoris) | Femoral nerve |
| **Medial** | Medial & Posterior Septa | Adductors | Obturator nerve |
| **Posterior** | Lateral & Posterior Septa | Flexors (Hamstrings) | Sciatic nerve |

*Mnemonic for Thigh Compartment Nerves:* **F**ront **F**emoral, **M**edial **M**akes **O**bturator, **P**osterior **P**ulls **S**ciatic. 

#### Intermuscular Septa of the Leg
The deep fascia of the leg firmly wraps the limb and sends two primary intermuscular septa inward to attach specifically to the [[Fibula]]. Together with the tibia, fibula, and the interosseous membrane, these septa divide the leg into three compartments: anterior, lateral, and posterior.

*   **Anterior Intermuscular Septum:**
    *   **Location:** Extends from the deep fascia to the anterior border of the fibula.
    *   **Function:** Separates the anterior (extensor) compartment from the lateral (peroneal/fibular) compartment.
*   **Posterior Intermuscular Septum:**
    *   **Location:** Extends from the deep fascia to the posterior border of the fibula.
    *   **Function:** Separates the lateral (peroneal/fibular) compartment from the posterior (flexor) compartment.

*Note:* The medial boundary of the anterior compartment and the anterior boundary of the posterior compartment are formed directly by the interosseous membrane and the tibia, without the need for a dedicated fascial septum.

##### Subdivisions of the Posterior Compartment of the Leg
The posterior compartment is the largest in the leg and is further subdivided into three distinct layers by two **transverse fascial septa**:
1.  **Deep Transverse Fascial Septum:** Separates the deep muscle group (Tibialis posterior, Flexor digitorum longus, Flexor hallucis longus) from the intermediate muscle group.
2.  **Superficial Transverse Fascial Septum:** Separates the intermediate muscle group (Soleus) from the most superficial muscle group (Gastrocnemius, Plantaris).

**Table: Compartments of the Leg**

| Compartment | Boundaries | Major Muscle Group | Primary Nerve Supply |
| :--- | :--- | :--- | :--- |
| **Anterior** | Tibia, Interosseous membrane, Anterior septum | Dorsiflexors | Deep peroneal (fibular) nerve |
| **Lateral** | Anterior & Posterior septa, Fibula | Evertors | Superficial peroneal (fibular) nerve |
| **Posterior** | Tibia, Interosseous membrane, Posterior septum | Plantar flexors | Tibial nerve |

#### Clinical and Functional Anatomy of Intermuscular Septa
1.  **Muscle Attachment Point:** Septa provide additional expansive surface area for the origin and insertion of muscles (e.g., the lateral intermuscular septum of the thigh provides attachment for the vastus lateralis anteriorly and the short head of the biceps femoris posteriorly).
2.  **Venous Return (The Calf Pump):** The unyielding fascial septa create tightly bound compartments. When muscles contract, they increase intra-compartmental pressure, aggressively squeezing deep veins to promote venous return against gravity. 
3.  **Pathology Containment:** They restrict the spread of localized infection, hemorrhage, or tumors from easily crossing over into neighboring compartments.
4.  **Compartment Syndrome:** Because these fascial septa are tough and inelastic, severe swelling or bleeding within a compartment drastically raises local tissue pressure. This can compress the contained neurovascular structures, leading to ischemia and necrosis (e.g., *Anterior tibial compartment syndrome*). Surgical release via fasciotomy is often required.

---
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
