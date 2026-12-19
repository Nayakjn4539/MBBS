---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1041
---
# Maxilla

### Introduction to Maxilla
The maxilla is the second largest bone of the face (the mandible being the largest). The two maxillae unite in the midline to form the entire upper jaw. Each maxilla contributes significantly to the formation of the facial skeleton, the nose, the mouth, the orbit, and the infratemporal and pterygopalatine fossae. 

### Side Determination
To determine the side of a disarticulated maxilla, hold it such that:
*   The **anterior surface** ends medially in a deeply concave border known as the nasal notch.
*   The **posterior surface** is distinctly convex.
*   The **alveolar process** (bearing the teeth sockets) is directed inferiorly. 
*   The **frontal process** points superiorly.

### Parts of the Maxilla
Each maxilla consists of a central **body** and **four processes**.

#### Body of the Maxilla
The body is roughly pyramidal in shape and contains a large air space called the maxillary sinus. It presents four surfaces:

1. **Anterior (Facial) Surface** 
   * Directed forwards and laterally.
   * **Nasal notch:** A deep concavity on the medial aspect that ends below in a sharp projection called the **anterior nasal spine**.
   * **Infraorbital foramen:** Located about 1 cm below the infraorbital margin; it transmits the infraorbital nerve and vessels.
   * **Incisive fossa:** A depression situated just above the incisor teeth.
   * **Canine fossa:** A larger, deeper depression lateral to the canine eminence.

2. **Posterior (Infratemporal) Surface** 
   * Convex in shape and directed backwards and laterally.
   * Features two or three small openings called **alveolar canals** which transmit the posterior superior alveolar nerves and vessels to the upper molar teeth.
   * **Maxillary tuberosity:** A rounded posteroinferior eminence that articulates superomedially with the pyramidal process of the palatine bone and provides origin laterally to the superficial head of the medial pterygoid muscle.

3. **Superior (Orbital) Surface** 
   * Smooth, triangular, and slightly concave.
   * Forms the greater part of the floor of the orbit.

4. **Medial (Nasal) Surface** 
   * Features a large, irregular opening called the **maxillary hiatus** leading into the maxillary sinus.
   * **Above the hiatus:** Features parts of air sinuses completed by the articulated ethmoid and lacrimal bones.
   * **Below the hiatus:** A smooth concave surface that forms part of the inferior meatus of the nasal cavity.
   * **Behind the hiatus:** A rough surface that articulates with the perpendicular plate of the palatine bone, enclosing the greater palatine canal.
   * **In front of the hiatus:** Contains the nasolacrimal groove, which is converted into the nasolacrimal canal (transmitting the nasolacrimal duct) by its articulation with the descending process of the lacrimal bone and the inferior nasal concha.

#### Processes of the Maxilla
1. **Frontal Process:** Projects upwards and backwards. It articulates anteriorly with the nasal bone, posteriorly with the lacrimal bone, and superiorly with the frontal bone. Its lateral surface is divided by a vertical ridge called the **anterior lacrimal crest**.
2. **Zygomatic Process:** A short, stout, lateral projection that articulates with the zygomatic bone to form the prominence of the cheek.
3. **Alveolar Process:** A thick, arched, spongy ridge projecting inferiorly that bears the sockets (alveoli) for the roots of the upper teeth. 
4. **Palatine Process:** A thick, horizontal plate projecting medially from the lowest part of the nasal surface. It articulates with the opposite palatine process to form the anterior two-thirds of the [[hard palate]].

> [!warning] Diagram Alert
> Anterior, lateral, and medial views of the maxilla showing its four surfaces, four processes, and the maxillary hiatus

### Age Changes in the Maxilla

| Age Group | Distinguishing Features |
| :--- | :--- |
| **Infant** | Transverse diameter is greater than the vertical diameter. The frontal process is very prominent. The body consists almost entirely of the alveolar process, with tooth sockets reaching the floor of the orbit. The maxillary sinus is a mere furrow on the lateral wall of the nose. |
| **Adult** | Vertical diameter becomes the greatest dimension due to the downward growth of the alveolar process and the expansion of the maxillary sinus. |
| **Old Age** | Reverts towards an infantile shape. The overall height is markedly reduced due to the absorption of the alveolar process following the loss of teeth. |

### Clinical Anatomy
* **Maxillary Sinusitis:** Infection of the maxillary sinus (sinusitis) is very common because its drainage ostium lies high up on its medial wall, making gravity drainage ineffective. Pain from maxillary sinusitis is often referred to the upper teeth and the skin over the infraorbital region because both the sinus and these structures are supplied by the maxillary nerve.
* **Tooth Extraction Risks:** The roots of the upper premolar and molar teeth are intimately related to the bony floor of the maxillary sinus. Improper or forceful extraction of these teeth can fracture the sinus floor, creating an abnormal communication between the oral cavity and the sinus (oro-antral fistula). 
* **Fractures:** The maxilla is a delicate bone of the viscerocranium and is highly susceptible to fractures from direct facial trauma (commonly categorized surgically by Le Fort classifications). 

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
