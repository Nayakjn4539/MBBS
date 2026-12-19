---
status: pending
tags: []
subject: Anatomy
topic: Thorax Bones
up: 426
---

# Vertebrochondral Ribs

**Definition and Classification**
The vertebrochondral ribs comprise the 8th, 9th, and 10th pairs of ribs within the thoracic cage. They belong to the broader category of false ribs (which includes ribs 8 through 12) because their costal cartilages do not articulate directly with the [[sternum]]. 
*   Instead of possessing a direct sternal insertion, the anterior costal cartilage of each of these ribs ends by fusing with the costal cartilage of the immediately preceding (next higher) rib.
*   Specifically, the 10th cartilage joins the 9th, the 9th joins the 8th, and the 8th joins the 7th cartilage.
*   By joining together in this sequential manner, these cartilages form the smooth, sloping costal margin on the anterolateral aspect of the [[thoracic wall]].

> [!warning] Diagram Alert
> anterior view of the thoracic cage demonstrating the costal cartilages of ribs 8 9 and 10 fusing sequentially to form the costal margin

**Anatomical Characteristics**
*   **Ribs 8 and 9** are classified as [[typical ribs]]. They possess a well-defined head with two articular demifacets, a neck, a tubercle for articulation with the transverse process, and a curved shaft with a prominent costal groove on its inferior internal surface.
*   **Rib 10** is classified as an atypical rib. Its head typically bears a single, complete articular facet for articulation with the body of the 10th thoracic vertebra (T10), and its transverse process usually lacks an articular facet.

**Articulations and Joints**
The vertebrochondral ribs form multiple critical connections, both anteriorly and posteriorly, to maintain the structural integrity and dynamic capability of the thorax.

| Joint Type | Location | Anatomical Features |
| :--- | :--- | :--- |
| **Costovertebral Joints** | Posterior | Synovial joints connecting the head of the rib to the vertebral bodies. Ribs 8 and 9 articulate with two adjacent vertebral bodies and the intervening [[intervertebral disc]]. Rib 10 articulates with a single vertebra (T10). |
| **Costotransverse Joints** | Posterior | Synovial joints connecting the tubercle of the rib to the transverse process of the corresponding vertebra (typical for Ribs 8 and 9; often absent or modified in Rib 10). |
| **Costochondral Joints** | Anterior | Primary cartilaginous joints (synchondroses) where the bony anterior end of the rib meets its respective costal cartilage. |
| **Interchondral Joints** | Anterior | The 8th and 9th cartilages connect to the next higher cartilage via [[synovial joints]]. The 10th cartilage is typically united to the 9th by fibrous tissue (syndesmosis). |

**Functional Anatomy and Respiration**
During inspiration, the vertebrochondral ribs play a pivotal role in the expansion of the thoracic cavity:
*   **Bucket-handle movement**: The midshaft of these lower ribs normally rests at a lower level than their anterior and posterior articular ends. When the shafts are elevated by the muscles of respiration, the middle portion swings outward and laterally.
*   This outward movement dramatically increases the transverse (lateral) dimensions of the thoracic cage, generating the negative intrathoracic pressure necessary to draw air into the lungs.

**Clinical Relevance**
*   **Rib Fractures**: The vertebrochondral ribs are vulnerable to blunt trauma, most commonly fracturing at their angles (the weakest point of the bone). Because of their inferior anatomical position, fractures of these lower ribs can result in penetrating injuries to underlying abdominal organs, primarily the [[spleen]], [[liver]], and [[kidneys]].
*   **Costochondritis**: The interchondral joints and costochondral joints along the costal margin can become inflamed, leading to localized, reproducible chest wall pain.

**Mnemonic**
To easily remember the classification of the ribs on exams:
*   *1 to 7 go straight to Heaven* (True ribs attach directly to the Sternum)
*   *8, 9, and 10 are False friends, they cling to Seven!* (Vertebrochondral ribs attach to the cartilage above them)
*   *11 and 12 just float around* (Floating ribs have no anterior attachment)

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
