---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Muscles
up: 367
---

# Clavipectoral Fascia

The clavipectoral fascia is a strong, fibrous sheet of deep connective tissue located in the pectoral region of the upper limb. It acts as a protective shield for the underlying neurovascular structures of the [[axilla]] and serves to anchor several important anatomical components. It is situated deep to the [[pectoralis major]] muscle.

#### Location and Attachments
The clavipectoral fascia spans the gap between the [[clavicle]] superiorly and the [[pectoralis minor]] muscle inferiorly. 

*   **Superior Attachment:** As it approaches the clavicle, the fascia splits into two layers (anterior and posterior) to enclose the [[subclavius]] muscle. These layers then firmly attach to the anterior and posterior lips of the subclavian groove on the inferior surface of the clavicle. The posterior layer continues superiorly with the investing layer of the deep cervical fascia.
*   **Inferior Attachment:** The fascia splits again to enclose the pectoralis minor muscle. At the caudal (lower) edge of the pectoralis minor, these layers reunite and continue downward to become the suspensory ligament of axilla. 
*   **Medial Attachment:** It blends with the external intercostal membrane of the upper intercostal spaces and attaches to the [[sternum]].
*   **Lateral Attachment:** It attaches to the coracoid process of the [[scapula]] and blends with the strong coracoclavicular ligament.

> [!warning] Diagram Alert
> sagittal section of the pectoral region showing the clavipectoral fascia descending from the clavicle, splitting to enclose the subclavius and pectoralis minor muscles, and continuing inferiorly as the suspensory ligament of axilla

#### Muscles Enclosed
The clavipectoral fascia uniquely splits to enclose two specific muscles in the pectoral region:
1.  **Subclavius** (Superiorly)
2.  **Pectoralis minor** (Inferiorly)

#### Structures Piercing the Clavipectoral Fascia
This is a high-yield examination topic. The fascia is pierced by four major neurovascular and lymphatic structures allowing communication between the pectoral region and the axilla. 

| Structure Piercing | Description |
| :--- | :--- |
| **[[Cephalic vein]]** | Ascends in the deltopectoral groove and pierces the fascia to drain into the [[axillary vein]]. |
| **Thoracoacromial artery** | A branch of the second part of the [[axillary artery]] (also called the thoracoacromial trunk); pierces the fascia to supply the pectoral region. |
| **Lateral pectoral nerve** | A branch of the lateral cord of the brachial plexus; pierces the fascia to provide motor innervation to the pectoralis major. |
| **Lymphatics** | Efferent lymphatic vessels from the mammary gland (breast) and pectoral region pierce the fascia to drain into the apical group of axillary lymph nodes. |

**Mnemonic to remember the piercing structures:**
**CALL**
*   **C**ephalic vein
*   **A**rtery (Thoracoacromial artery)
*   **L**ateral pectoral nerve
*   **L**ymphatics

#### Functional and Clinical Significance
*   **Formation of the Armpit:** The downward continuation of the clavipectoral fascia is known as the suspensory ligament of axilla. This ligament tethers the axillary skin and the axillary fascia to the floor of the axilla. When the arm is abducted, it pulls the skin of the armpit upward, producing the characteristic hollow shape of the axilla.
*   **Surgical Landmark:** During surgeries involving the axillary artery or brachial plexus blockades, the clavipectoral fascia acts as a major physical barrier and a landmark. The pectoralis minor (which the fascia encloses) is the key landmark dividing the axillary artery into its three parts.
*   **Route for Metastasis:** The lymphatics piercing this fascia provide a direct route for malignant cells from [[breast cancer]] to spread from the mammary gland directly to the apical axillary lymph nodes.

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
