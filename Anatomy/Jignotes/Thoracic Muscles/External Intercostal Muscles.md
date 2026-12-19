---
status: pending
tags: []
subject: Anatomy
topic: Thoracic Muscles
up: 472
---

# External Intercostal Muscles

The external intercostal muscles are the most superficial layer of the intrinsic muscles of the [[thoracic wall]], occupying the 11 paired intercostal spaces. They play a crucial role in the biomechanics of the thoracic cage during respiration.

#### Attachments and Fiber Direction
*   **Origin**: The muscle fibers arise from the lower border of the rib above.
*   **Insertion**: The fibers attach to the blunt upper border of the rib below.
*   **Direction of Fibers**: The muscle fibers run anteroinferiorly (downwards, forwards, and medially). 

#### Extent and Membrane Formation
The external intercostal muscle does not stretch across the entire length of the intercostal space as fleshy muscle fibers:
*   **Posterior Extent**: The fleshy muscle extends from the tubercle of the rib posteriorly. At its posterior end, the muscle is continuous with the posterior fibers of the superior costotransverse ligament.
*   **Anterior Extent**: The muscle fibers end at the costochondral junction anteriorly.
*   **External Intercostal Membrane**: Between the costochondral junction and the lateral border of the [[sternum]], the muscle is replaced by a thin aponeurotic sheet known as the external intercostal membrane (or anterior intercostal membrane). 

#### Innervation and Vascular Supply
*   **Nerve Supply**: Each muscle is innervated by the corresponding intercostal nerve of its respective intercostal space. 
*   **Topographical Relation**: The primary neurovascular bundle (comprising the intercostal vein, intercostal artery, and intercostal nerve) courses along the costal groove of the upper rib. This bundle is situated in the neurovascular plane between the internal intercostal muscle and the innermost intercostal muscle, meaning the external intercostal muscle is separated from the main neurovascular bundle by the internal layer.

#### Function
*   **Action**: Contraction of the external intercostal muscles elevates the [[ribs]]. 
*   **Role in Respiration**: Working in synergy with the [[diaphragm]], they are the primary muscles driving active [[inspiration]] by expanding the anteroposterior and lateral dimensions of the thoracic cavity.

### Summary of External Intercostal Muscle 

| Feature | Description |
| :--- | :--- |
| **Origin** | Lower border of the rib above |
| **Insertion** | Upper border of the rib below |
| **Fiber Direction** | Anteroinferiorly (downwards and medially) |
| **Extent** | From the tubercle of the rib (posterior) to the costochondral junction (anterior) |
| **Membranous Part** | External intercostal membrane from the costochondral junction to the sternum |
| **Nerve Supply** | Corresponding intercostal nerve |
| **Primary Action** | Elevates the ribs to assist in inspiration |

> **Mnemonic:** 
> To remember the direction of the fibers for the external and internal intercostals:
> **"External Intercostals = Hands in your front pockets"** (Fibers point downwards, forwards, and medially). 
> **"Internal Intercostals = Hands in your back pockets"** (Fibers point downwards, backwards, and laterally).

> [!warning] Diagram Alert
> cross section of an intercostal space showing the external intercostal muscle, internal intercostal muscle, innermost intercostal muscle, and the neurovascular bundle in the costal groove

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
