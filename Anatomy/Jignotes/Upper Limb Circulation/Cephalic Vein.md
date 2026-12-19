---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Circulation
up: 340
---

# Cephalic Vein

The cephalic vein is the principal preaxial vein of the upper limb. It is a major superficial vein that plays a crucial role in the venous drainage of the upper extremity, running from the hand up to the shoulder region where it empties into the deep venous system.

#### Origin and Course
The cephalic vein originates on the lateral (radial) side of the hand and ascends through the upper limb. Its course can be divided into distinct anatomical regions:

*   **Hand and Wrist**: It begins from the lateral end of the [[dorsal venous arch]] (or dorsal venous plexus) of the hand. It courses proximally through the roof of the anatomical snuffbox on the radial side of the wrist.
*   **Forearm**: The vein winds around the lateral border of the distal part of the forearm to reach its anterior surface. It ascends on the anterolateral aspect of the forearm. 
*   **Elbow**: Anterior to the [[elbow joint]], it runs superficial to the groove between the [[brachioradialis]] and [[biceps brachii]]. At this level, it gives off the [[median cubital vein]], which runs obliquely upwards and medially to connect with the [[basilic vein]].
*   **Arm**: Above the elbow, it ascends along the lateral border of the biceps brachii muscle within the [[superficial fascia]]. It then enters the deltopectoral groove (the cleft between the [[pectoralis major]] and the [[deltoid]] muscles).
*   **Termination**: Proximally, it enters the infraclavicular fossa (or deltopectoral triangle), passes posterior to the clavicular head of the pectoralis major, and pierces the [[clavipectoral fascia]]. It finally crosses the [[axillary artery]] to terminate by draining into the [[axillary vein]] near the tip of the coracoid process.

> [!warning] Diagram Alert
> Anterior view of the upper limb demonstrating the origin, ascending course, and termination of the cephalic vein, including its connection to the basilic vein via the median cubital vein

#### Summary of the Cephalic Vein Course

| Region | Anatomical Landmarks & Relations |
| :--- | :--- |
| **Origin** | Lateral end of the dorsal venous arch |
| **Wrist** | Crosses the roof of the anatomical snuffbox |
| **Forearm** | Anterolateral surface, receives lateral tributaries |
| **Elbow** | Lateral to biceps brachii; connected to basilic vein by median cubital vein |
| **Arm** | Ascends in the deltopectoral groove between deltoid and pectoralis major |
| **Termination** | Pierces clavipectoral fascia in the deltopectoral triangle to join the axillary vein |

#### Tributaries and Interconnections
*   **Accessory Cephalic Vein**: An occasional tributary that arises from venous plexuses on the dorsum of the forearm and joins the cephalic vein near the elbow.
*   **Median Cubital Vein**: A large communicating branch in the [[cubital fossa]] that shunts blood from the cephalic vein to the basilic vein.
*   **Jugular Communication**: The cephalic vein frequently gives off a small communicating branch that crosses anterior to the [[clavicle]] to join the external jugular vein in the neck.

#### Clinical Anatomy

*   **Venepuncture and Intravenous Infusions**: The cephalic vein is a preferred site for inserting intravenous lines and drawing blood. It is highly accessible at its origin in the anatomical snuffbox and at the cubital fossa (via the median cubital vein).
*   **Central Venous Access**: Due to its direct pathway into the axillary vein and subsequently the [[subclavian vein]], the cephalic vein within the clavipectoral triangle can be isolated and utilized for inserting central venous catheters, pacemakers, or port-a-caths.
*   **Collateral Venous Return**: In cases where a segment of the axillary vein must be surgically removed (e.g., during a radical mastectomy with axillary lymph node dissection), the small communicating vein connecting the cephalic vein to the external jugular vein undergoes significant enlargement to maintain adequate venous drainage from the upper limb.
*   **Clavicular Fractures**: Because of the communicating branch crossing anterior to the clavicle, a fracture of the clavicle may rupture this vessel, leading to the formation of a massive [[haematoma]] (localized collection of blood).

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
